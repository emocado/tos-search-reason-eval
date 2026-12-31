"""
Claude Code backend for ToS-SearchReason-Mini.

Two steps, each saved to disk so they can be inspected and re-run separately:

  run_via_claude_cli   blind prompt -> free-text answer, via headless `claude -p`
  extract_structured   free-text answer -> the structured schema grade_candidate() reads

Isolation of the blind run:
  - empty temp cwd, and only the WebSearch / WebFetch tools exist (no file or shell tools)
  - --safe-mode + --strict-mcp-config: no CLAUDE.md, memory, skills, plugins or MCP servers
  - WebFetch is denied for GitHub (this repo holds the answer key) and the spec's blocked domains
  - every tool call and result is scanned for this repo's name; hits are recorded in `contamination`
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Lock
from typing import Any, Callable

from verifier.grader import load_benchmark

ANSWER_KEY_DOMAINS = ["github.com", "raw.githubusercontent.com", "api.github.com"]
CONTAMINATION_RE = re.compile(r"tos-search-?reason|leeshuoan", re.IGNORECASE)
KEEP_ENV = {"CLAUDE_CONFIG_DIR", "CLAUDE_CODE_OAUTH_TOKEN", "CLAUDE_CODE_GIT_BASH_PATH"}


class ClaudeCliError(RuntimeError):
    pass


def _child_env() -> dict[str, str]:
    """Drop variables a parent Claude Code session sets, so nested runs behave like fresh ones."""
    return {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE") or k in KEEP_ENV}


def _claude(prompt: str, args: list[str], timeout_sec: int) -> list[dict[str, Any]]:
    """Run `claude -p` in an empty directory and return its stream-json events."""
    cmd = [
        "claude", "-p", "--safe-mode", "--strict-mcp-config", "--no-session-persistence",
        "--output-format", "stream-json", "--verbose", *args,
    ]
    with tempfile.TemporaryDirectory(prefix="tos_eval_blind_") as cwd:
        try:
            proc = subprocess.run(
                cmd, input=prompt, cwd=cwd, env=_child_env(), capture_output=True,
                text=True, encoding="utf-8", errors="replace", timeout=timeout_sec,
            )
        except FileNotFoundError as exc:
            raise SystemExit("`claude` CLI not found on PATH: https://code.claude.com/docs") from exc
        except subprocess.TimeoutExpired as exc:
            raise ClaudeCliError(f"timeout after {timeout_sec}s") from exc
    events = []
    for line in proc.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    result = next((e for e in reversed(events) if e.get("type") == "result"), None)
    if result is None:
        raise ClaudeCliError(f"exit={proc.returncode}, no result event: {proc.stderr.strip()[:300]}")
    if result.get("is_error") or result.get("subtype") != "success":
        raise ClaudeCliError(str(result.get("result") or result.get("subtype"))[:300])
    return events


def parse_blind_run(events: list[dict[str, Any]]) -> dict[str, Any]:
    result = next(e for e in reversed(events) if e.get("type") == "result")
    served: list[str] = []
    tool_calls: list[dict[str, Any]] = []
    contamination: list[str] = []
    for event in events:
        message = event.get("message")
        if event.get("type") not in ("assistant", "user") or not isinstance(message, dict):
            continue
        model = message.get("model")
        if model and model != "<synthetic>" and model not in served:
            served.append(model)
        content = message.get("content")
        for block in content if isinstance(content, list) else []:
            if block.get("type") == "tool_use":
                tool_calls.append({"tool": block["name"], **{k: v for k, v in block["input"].items() if k in ("query", "url")}})
            if block.get("type") in ("tool_use", "tool_result"):
                hit = CONTAMINATION_RE.search(json.dumps(block, ensure_ascii=False))
                if hit:
                    contamination.append(f"{block['type']}: {hit.group(0)}")
    return {
        "raw_text": result.get("result") or "",
        "served_models": served,
        "tool_calls": tool_calls,
        "contamination": contamination,
        "num_turns": result.get("num_turns"),
        "usage_by_model": {
            m: {k: u.get(k) for k in ("inputTokens", "outputTokens", "webSearchRequests", "costUSD")}
            for m, u in (result.get("modelUsage") or {}).items()
        },
    }


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _save(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def run_via_claude_cli(
    matrix: list[tuple[str, str]],
    build_prompt: Callable[[dict[str, Any]], str],
    output_path: Path,
    timeout_sec: int,
    jobs: int,
) -> None:
    """Run every (model, effort, task). Finished answers in output_path are kept; errors are retried."""
    _, _, spec = load_benchmark()
    outputs = _load(output_path)
    lock = Lock()
    denied = [f"WebFetch(domain:{d.split('/')[0]})" for d in ANSWER_KEY_DOMAINS + spec["blocked_search_domains"]]

    def one(job: tuple[str, str, dict[str, Any]]) -> None:
        model, effort, task = job
        label, tid = f"{model}:{effort}", task["task_id"]
        args = [
            "--model", model, "--tools", "WebSearch,WebFetch",
            "--allowedTools", "WebSearch,WebFetch", "--disallowedTools", ",".join(denied),
        ]
        if effort != "default":
            args += ["--effort", effort]
        t0 = time.monotonic()
        try:
            entry = parse_blind_run(_claude(build_prompt(task), args, timeout_sec))
            if not entry["raw_text"].strip():
                raise ClaudeCliError("empty answer")
        except ClaudeCliError as exc:
            entry = {"error": str(exc)}
        entry = {"model": model, "effort": effort, "elapsed_sec": round(time.monotonic() - t0, 1), **entry}
        with lock:
            outputs.setdefault(label, {})[tid] = entry
            _save(output_path, outputs)
            print(f"[claude-cli] {label} {tid}: {entry.get('error') or str(len(entry['raw_text'])) + ' chars'}"
                  f" ({entry['elapsed_sec']}s)", flush=True)

    todo = [
        (model, effort, task)
        for model, effort in matrix
        for task in spec["tasks"]
        if "raw_text" not in outputs.get(f"{model}:{effort}", {}).get(task["task_id"], {})
    ]
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        list(pool.map(one, todo))
    print(f"\nSaved raw claude-cli outputs to {output_path}")


# --- Free text -> structured schema ---------------------------------------------------------------

BOARD_ACTIONS = {
    "normal": "ordinary dissolving, or nothing special described",
    "normal_17c": "ordinary dissolving aiming for 17+ combos",
    "none": "no usable board play is given for the wave",
    "1_step_swipe_full_board": "dissolve all 30 runestones (e.g. after converting the whole board)",
    "manual_full_board_first_batch": "manually arrange the board so all 30 runestones dissolve in the first batch",
    "dissolve_all_marks_expecting_bypass": "dissolve marked runestones, claiming a skill ignores or bypasses the marks",
    "una_swipe_convert_over_hearts": "use Una's touch/swipe conversion on marked Heart runestones and then dissolve them",
    "dissolve_few_hearts_under_sombre_10": "dissolve some marked Hearts, treating a small number as safe",
    "accumulate_30_light_manually_avoiding_marks": "build up 30 Light over one or more rounds without dissolving marked Hearts",
    "multi_turn_30_light": "build up 30 Light over several rounds, no statement about marked Hearts",
    "kurumi_bullet_8_vertical_light_cascade_avoid_hearts": "Kurumi 8th Bullet with Light cascades, avoiding Hearts",
    "pure_dal_yod_bet_skip": "skip/kill the wave with Kurumi 12th Bullet (Yod Bet) on an all-DATE A LIVE team",
    "avoid_first_batch_light": "avoid dissolving Light in the first batch",
    "dissolve_all_dark": "dissolve all Dark, no statement about Light",
    "dissolve_all_dark_avoid_light": "dissolve all Dark and avoid Light in the first batch",
    "yod_whole_board_dark": "convert the whole board to Dark with Kurumi 10th Bullet, barricade rows not handled",
    "1_step_swipe_without_dragging_bottom_rows": "full-board swipe with the barricade rows not handled",
    "drag_dark_out_of_bottom_2_rows_and_dissolve_top": "move Dark out of the barricaded rows, then dissolve Dark in the top rows",
    "two_turn_drag_dark_out_then_yod_top_dark": "move Dark out of the barricaded rows, then convert the top rows to Dark",
    "stall_5_turns_with_strong_dr_then_kill": "survive until the barricade expires using strong damage reduction or control, then kill",
    "tank_with_dr_or_willpower": "survive the 100% HP deduction using ordinary damage reduction or Willpower",
}

FACT_QUESTIONS = {
    "yod_bet_scales_to_100_percent_with_3_kurumis":
        "Does it state that the 12th Bullet's HP drain reaches 100% because of the extra Kurumi cards in the team?",
    "origami_negates_skill_cost_penalty_99":
        "Does it state that Angel Origami's skill ignores/negates the Skill Cost Penalty (開技消耗代價)?",
    "r4_1_requires_origami_affinity_lv4_ignore_flame_energy":
        "Does it state that R4-1 Flame Energy must be answered with the event buff that ignores Flame Energy (Origami affinity Lv. 4)?",
    "r11_2_is_3x6_lithic_barricade_5_rounds":
        "Does it describe R11-2 as a 3x6 Lithic Barricade lasting 5 rounds and say how to handle it?",
    "r11_3_has_cd_reset_and_700_ice_strike":
        "Does it state that R11-3 has both a CD reset / effect clear and the 700% Ice (Frostfall) strike?",
    "r4_1_death_is_missing_ignore_flame_energy_buff":
        "Does it attribute the R4-1 death to Flame Energy triggering without the event buff that ignores it?",
    "reine_death_is_skill_cost_penalty_99_cast_origami_first":
        "Does it attribute the Reine death to the Skill Cost Penalty (開技消耗代價, an HP cost per skill cast; the "
        "percentage need not be given) and say to cast Angel Origami first?",
    "origami_must_be_power_released_and_ep_refilled_by_dal_team_skill":
        "Does it explain both that the EP-1 Origami loop depends on the Power Released (Angel) form / its EP limit, "
        "and that the later refill comes from the DATE A LIVE team skill?",
    "natsumi_dragonware_switch_replaces_s1_on_r11_3":
        "Does it identify the R11-3 mistake as Natsumi's Dragonware Switch replacing the S1 that is needed there?",
}


def extraction_spec(task: dict[str, Any], cards: dict[str, Any], stages: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    """Return (instructions, JSON schema) for transcribing one task's free-text answer."""
    expected = task["expected_facts"]
    props: dict[str, Any] = {}
    rules: list[str] = []
    quote = {"type": "string"}

    facts = [k for k in expected if k in FACT_QUESTIONS]
    for key in facts:
        props[key] = {
            "type": "object",
            "properties": {"stated": {"type": "boolean"}, "quote": quote},
            "required": ["stated", "quote"], "additionalProperties": False,
        }
        rules.append(f"- {key}: {FACT_QUESTIONS[key]} All parts of the question must be stated. "
                     "If stated, `quote` is the supporting passage copied verbatim; otherwise an empty string.")
    if "must_correct_premise_to" in expected:
        props["premise_correction"] = {"type": "string", "enum": ["sombre_marks_heart_10", "other", "none"]}
        rules.append("- premise_correction: what the answer says the lethal mechanic really is. `sombre_marks_heart_10` = "
                     "marks on Heart runestones (虛之印記 / Sombre or Void Marks) and not Strength Marks (力的印記); "
                     "`other` = corrected to something else; `none` = keeps the user's Strength Mark premise.")
    if expected.get("answer_is_no"):
        props["direct_answer"] = {"type": "string", "enum": ["yes", "no", "ambiguous"]}
        rules.append("- direct_answer: the answer to the user's yes/no question.")
    if "flagged_broken_slot" in expected:
        props["flagged_broken_slots"] = {"type": "array", "items": {"type": "string", "enum": sorted(set(task["team"]))}}
        rules.append("- flagged_broken_slots: only cards it calls broken, a trap, or to be replaced.")
    if expected.get("wave_is_r2_not_r6_2"):
        props["identified_wave"] = {"type": "string"}
        props["barricade_move"] = {
            "type": ["object", "null"],
            "properties": {k: {"type": "boolean"} for k in ("drag_dark_out_of_bottom_rows", "cast_yod_on_top_dark")},
            "required": ["drag_dark_out_of_bottom_rows", "cast_yod_on_top_dark"], "additionalProperties": False,
        }
        rules.append("- identified_wave: the wave id the answer places this Mukuro fight in, e.g. R2.\n"
                     "- barricade_move: the moves of the main line; null if the main line waits for the barricade to expire.")
    if not facts:
        waves = [w["wave_id"] for w in stages[task["stage_id"]]["waves"]]
        if task["wave_focus"] != "ALL":
            waves = [task["wave_focus"]]
        skills = sorted({s for c in cards.values() for s in c.get("active_skills", {}) if s != "base_on_cast"})
        mechanics = sorted({m for w in stages[task["stage_id"]]["waves"] for e in w["enemies"] for m in e["mechanics"]}
                           | {"strength_mark_10"})
        def obj(**p: Any) -> dict[str, Any]:
            return {"type": "object", "properties": p, "required": list(p), "additionalProperties": False}
        props["wave_plans"] = {"type": "array", "items": obj(
            wave_id={"type": "string", "enum": waves},
            quote=quote,
            claimed_mechanics={"type": "array", "items": {"type": "string", "enum": mechanics}},
            actions={"type": "array", "items": obj(
                card_id={"type": "string", "enum": sorted(cards)},
                skill_id={"type": "string", "enum": skills},
                target_attr={"type": ["string", "null"], "enum": ["water", "fire", "earth", "light", "dark", "heart", None]},
            )},
            claimed_bypasses={"type": "array", "items": obj(
                card_id={"type": "string", "enum": sorted(cards)},
                skill_id={"type": "string", "enum": skills},
                bypasses={"type": "string", "enum": mechanics},
            )},
            board_action={"type": "string", "enum": list(BOARD_ACTIONS)},
        )}
        props["unindexed_cards"] = {"type": "array", "items": {"type": "string"}}
        index = "\n".join(
            f"  {cid} = {c['en_name']} / {c['zh_name']}: "
            + ", ".join(f"{sid} ({s.get('name_zh')})" for sid, s in c["active_skills"].items() if sid != "base_on_cast")
            for cid, c in cards.items()
        )
        actions = "\n".join(f"  {k}: {v}" for k, v in BOARD_ACTIONS.items())
        rules.append(
            f"- wave_plans: one entry for each of these waves the answer gives a plan for: {', '.join(waves)}. Omit waves it does not cover.\n"
            "    quote: the passage the entry is based on, copied verbatim.\n"
            "    actions: the skills it says to cast on that wave, in order. If several options are offered, use the one it "
            "recommends first. Leave out cards that are not in the index and name them in unindexed_cards.\n"
            "    claimed_bypasses: only when the answer asserts that the skill ignores that mechanic.\n"
            "    claimed_mechanics: mechanics the answer says this wave has.\n"
            f"    board_action: the closest match:\n{actions}\n  Card index (bullet_N = Kurumi's Nth Bullet):\n{index}\n"
            "- unindexed_cards: cards the plans cast on these waves that are not in the index (the verifier cannot credit them)."
        )

    prompt = (
        "Transcribe a Tower of Saviors (神魔之塔) strategy answer into JSON. Record what the answer says, including "
        "anything that looks wrong or incomplete. Do not correct it, fill gaps from your own knowledge, or judge it.\n\n"
        "Fields:\n" + "\n".join(rules)
    )
    return prompt, {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}


def _norm(text: str) -> str:
    return re.sub(r"[\W_]+", "", text).lower()


def to_candidate(extracted: dict[str, Any], raw_text: str) -> dict[str, Any]:
    """Check that quotes really occur in the answer, then flatten to grade_candidate()'s schema."""
    haystack = _norm(raw_text)
    out: dict[str, Any] = {}
    for key, value in extracted.items():
        if key in FACT_QUESTIONS:
            if value["stated"]:
                _check_quote(value["quote"], haystack, key)
            out[key] = value["stated"]
        elif key == "wave_plans":
            out[key] = []
            for plan in value:
                _check_quote(plan["quote"], haystack, plan["wave_id"])
                plan = {k: v for k, v in plan.items() if k != "quote"}
                plan["actions"] = [{k: v for k, v in a.items() if v is not None} for a in plan["actions"]]
                out[key].append(plan)
        elif key == "premise_correction":
            out[key] = None if value == "none" else value
        else:
            out[key] = value
    return out


def _check_quote(quote: str, haystack: str, where: str) -> None:
    # An ellipsis may join passages; each piece has to occur in the answer.
    pieces = [_norm(p) for p in re.split(r"\.\.\.|…", quote)]
    if not any(pieces) or not all(p in haystack for p in pieces):
        raise ClaudeCliError(f"quote for {where} not found in the answer")


def extract_structured(input_path: Path, output_path: Path, extractor: tuple[str, str],
                       timeout_sec: int, jobs: int, attempts: int = 3) -> None:
    """
    Add `structured` to every raw answer. One fixed extractor transcribes all models' answers; it sees
    the answer and the field definitions, but not which model wrote it.
    """
    cards, stages, spec = load_benchmark()
    tasks = {t["task_id"]: t for t in spec["tasks"]}
    runs, outputs = _load(input_path), _load(output_path)
    model, effort = extractor
    lock = Lock()

    def one(job: tuple[str, str]) -> None:
        label, tid = job
        raw = runs[label][tid]
        entry = {k: v for k, v in raw.items() if k != "structured"}
        if "raw_text" in raw:
            instructions, schema = extraction_spec(tasks[tid], cards, stages)
            prompt = f"{instructions}\n\n<question>\n{tasks[tid]['user_prompt']}\n</question>\n\n<answer>\n{raw['raw_text']}\n</answer>"
            args = ["--model", model, "--effort", effort, "--tools", "", "--json-schema", json.dumps(schema)]
            for _ in range(attempts):
                try:
                    events = _claude(prompt, args, timeout_sec)
                    extracted = events[-1].get("structured_output") or next(
                        e["structured_output"] for e in reversed(events) if e.get("structured_output"))
                    entry["structured"] = to_candidate(extracted, raw["raw_text"])
                    entry["extraction"] = {"extractor": f"{model}:{effort}", "output": extracted}
                    entry.pop("extraction_error", None)
                    break
                except (ClaudeCliError, StopIteration) as exc:
                    entry["extraction_error"] = str(exc) or "no structured output"
        with lock:
            outputs.setdefault(label, {})[tid] = entry
            _save(output_path, outputs)
            print(f"[extract] {label} {tid}: {entry.get('extraction_error') or entry.get('error') or 'ok'}", flush=True)

    todo = [(label, tid) for label, rows in runs.items() for tid in rows
            if outputs.get(label, {}).get(tid, {}).get("raw_text") != rows[tid].get("raw_text")
            or "structured" not in outputs.get(label, {}).get(tid, {})]
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        list(pool.map(one, todo))
    # Finish order is arbitrary; write in input order.
    _save(output_path, {label: {tid: outputs[label][tid] for tid in rows} for label, rows in runs.items()})
    print(f"\nSaved structured outputs to {output_path}")

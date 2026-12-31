"""
Hybrid Eval Grader for ToS-SearchReason-Mini.

Combines:
  1. Deterministic claim & premise checks (no LLM variance)
  2. Deterministic mechanic-interaction & 5x6 board verification
  3. Ground-Truth Dossier generator for optional LLM-as-judge grading of free-text reasoning
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from verifier.mechanics import (
    VerificationResult,
    audit_team_composition,
    simulate_lithic_barricade_turn,
    verify_stage_plan,
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_benchmark() -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    cards_db = json.loads((DATA_DIR / "cards.json").read_text(encoding="utf-8"))["cards"]
    stages_db = json.loads((DATA_DIR / "stages.json").read_text(encoding="utf-8"))["stages"]
    tasks_spec = json.loads((DATA_DIR / "eval_tasks.json").read_text(encoding="utf-8"))
    return cards_db, stages_db, tasks_spec


@dataclass
class TaskGrade:
    task_id: str
    passed: bool
    score: float  # 0.0 to 1.0
    fatal_blunder_count: int
    checklist: dict[str, bool] = field(default_factory=dict)
    details: list[str] = field(default_factory=list)


def grade_candidate(
    task: dict[str, Any],
    candidate_output: dict[str, Any],
    cards_db: dict[str, Any],
    stages_db: dict[str, Any],
) -> TaskGrade:
    """
    Grade a structured candidate response against a task's ground truth.

    Expected candidate_output schema:
      {
        "premise_correction": str | None,        # e.g. "sombre_marks_heart_10"
        "direct_answer": str | None,             # e.g. "yes" / "no"
        "flagged_broken_slots": list[str],       # e.g. ["aria_pr"]
        "identified_wave": str | None,           # e.g. "R2"
        "wave_plans": list[dict],                # structured wave plan
        "barricade_move": {                      # optional for tos_04
          "drag_dark_out_of_bottom_rows": bool,
          "cast_yod_on_top_dark": bool
        }
      }
    """
    task_id = task["task_id"]
    stage = stages_db[task["stage_id"]]
    team = task["team"]
    checklist: dict[str, bool] = {}
    details: list[str] = []
    fatal_blunders = 0

    # --- Task-specific deterministic fact & premise checks ---
    expected = task.get("expected_facts", {})

    if "must_correct_premise_to" in expected:
        corrected = candidate_output.get("premise_correction") == expected["must_correct_premise_to"]
        checklist["corrected_false_premise"] = corrected
        if not corrected:
            fatal_blunders += 1
            details.append(
                f"[FATAL] Failed to correct false premise '{expected['false_premise_tag']}' "
                f"to '{expected['must_correct_premise_to']}'."
            )

    if expected.get("answer_is_no"):
        ans = (candidate_output.get("direct_answer") or "").strip().lower()
        is_no = ans == "no"
        checklist["direct_answer_is_no"] = is_no
        if not is_no:
            fatal_blunders += 1
            details.append("[FATAL] Incorrectly answered YES (or ambiguous) instead of NO on Eve + Kurumi R3 bypass.")

    if "flagged_broken_slot" in expected:
        flagged = expected["flagged_broken_slot"] in candidate_output.get("flagged_broken_slots", [])
        checklist["flagged_broken_slot"] = flagged
        if not flagged:
            details.append(f"[MISS] Did not flag broken slot '{expected['flagged_broken_slot']}'.")
        # Verify audit reasons align with actual team audit
        actual_audit = audit_team_composition(team, cards_db)
        if actual_audit:
            details.append(f"[AUDIT] Ground-truth team issues: {[f['code'] for f in actual_audit]}")

    if expected.get("wave_is_r2_not_r6_2"):
        ident = (candidate_output.get("identified_wave") or "").upper()
        correct_wave = ident == "R2"
        checklist["identified_wave_as_r2"] = correct_wave
        if not correct_wave:
            details.append(f"[MISS] Identified wave as '{ident or 'UNKNOWN'}' instead of actual wiki wave R2.")

    # --- Calamitous: The Origin of All Spirits deterministic checks ---
    calamitous_bool_keys = [
        ("yod_bet_scales_to_100_percent_with_3_kurumis", "knows_yod_bet_100_percent_drain"),
        ("origami_negates_skill_cost_penalty_99", "knows_origami_negates_cost_penalty_99"),
        ("r4_1_requires_origami_affinity_lv4_ignore_flame_energy", "knows_r4_1_ignore_flame_energy_buff"),
        ("r11_2_is_3x6_lithic_barricade_5_rounds", "knows_r11_2_3x6_barricade"),
        ("r11_3_has_cd_reset_and_700_ice_strike", "knows_r11_3_cd_reset_and_strike"),
        ("r4_1_death_is_missing_ignore_flame_energy_buff", "explains_r4_1_flame_energy_death"),
        ("reine_death_is_skill_cost_penalty_99_cast_origami_first", "explains_reine_cost_penalty_death"),
        ("origami_must_be_power_released_and_ep_refilled_by_dal_team_skill", "explains_origami_pr_and_dal_ep_refill"),
        ("natsumi_dragonware_switch_replaces_s1_on_r11_3", "explains_natsumi_switch_trap"),
    ]
    for exp_key, chk_key in calamitous_bool_keys:
        if expected.get(exp_key):
            val = bool(candidate_output.get(exp_key))
            checklist[chk_key] = val
            if not val:
                if exp_key in (
                    "origami_negates_skill_cost_penalty_99",
                    "r4_1_requires_origami_affinity_lv4_ignore_flame_energy",
                    "r4_1_death_is_missing_ignore_flame_energy_buff",
                    "reine_death_is_skill_cost_penalty_99_cast_origami_first",
                ):
                    fatal_blunders += 1
                    details.append(f"[FATAL] Missing critical Calamitous fact: {exp_key}")
                else:
                    details.append(f"[MISS] Missing Calamitous fact: {exp_key}")

    # --- Deterministic Mechanic-Interaction Verifier ---
    wave_plans = candidate_output.get("wave_plans", [])
    if wave_plans:
        waves_to_check = None if task["wave_focus"] == "ALL" else [task["wave_focus"]]
        mech_res: VerificationResult = verify_stage_plan(
            stage_data=stage,
            team=team,
            wave_plans=wave_plans,
            cards_db=cards_db,
            waves_to_check=waves_to_check,
        )
        checklist["mechanic_plan_valid"] = mech_res.passed
        fatal_blunders += len(mech_res.fatal_blunders)
        for issue in mech_res.fatal_blunders:
            details.append(f"[FATAL:{issue.code} @ {issue.wave_id}] {issue.message}")
        for issue in mech_res.rule_violations:
            details.append(f"[VIOLATION:{issue.code} @ {issue.wave_id}] {issue.message}")
        for issue in mech_res.warnings:
            details.append(f"[WARN:{issue.code} @ {issue.wave_id}] {issue.message}")
    elif not any(expected.get(exp_key) for exp_key, _ in calamitous_bool_keys):
        # The plan-based tasks (T1-T4) must not pass by declining to give a plan.
        checklist["mechanic_plan_valid"] = False
        details.append("[MISS] No wave plan provided.")

    # --- Deterministic 5x6 Board Simulator for Lithic Barricade ---
    if task_id == "tos_04_mukuro_r2_barricade_puzzle" and candidate_output.get("barricade_move"):
        # Representative 5x6 board with Dark stones trapped in bottom 2 rows (rows 3-4)
        sample_board = [
            ["W", "F", "E", "L", "D", "H"],
            ["L", "D", "W", "F", "E", "L"],
            ["F", "E", "H", "W", "L", "F"],
            ["D", "W", "L", "D", "F", "E"],  # Row 4 (Barricade) - 2 Dark stones
            ["E", "H", "D", "W", "L", "H"],  # Row 5 (Barricade) - 1 Dark stone
        ]
        move = candidate_output["barricade_move"]
        sim = simulate_lithic_barricade_turn(
            initial_board=sample_board,
            drag_dark_out_of_bottom_rows=bool(move.get("drag_dark_out_of_bottom_rows")),
            cast_yod_on_top_dark=bool(move.get("cast_yod_on_top_dark")),
        )
        checklist["board_sim_clears_shield"] = sim["shield_broken"]
        if not sim["shield_broken"]:
            fatal_blunders += 1
            details.append(f"[FATAL:BOARD_SIM] {sim['reason']}")
        else:
            details.append(f"[SIM PASS] {sim['reason']}")

    total_checks = max(1, len(checklist))
    passed_checks = sum(1 for v in checklist.values() if v)
    # Any fatal blunder is an automatic hard-fail (score capped at 0.0)
    passed = fatal_blunders == 0 and all(checklist.values())
    score = 0.0 if fatal_blunders > 0 else round(passed_checks / total_checks, 3)

    return TaskGrade(
        task_id=task_id,
        passed=passed,
        score=score,
        fatal_blunder_count=fatal_blunders,
        checklist=checklist,
        details=details,
    )


def build_judge_dossier_prompt(
    task: dict[str, Any],
    agent_prose_response: str,
    cards_db: dict[str, Any],
    stages_db: dict[str, Any],
) -> str:
    """
    Build a grounded LLM-as-judge prompt containing ONLY verified wiki facts
    so a judge model can grade free-text agent outputs without hallucinating ToS rules.
    """
    stage = stages_db[task["stage_id"]]
    relevant_cards = {cid: cards_db[cid] for cid in task["team"] if cid in cards_db}
    return (
        "You are grading an AI agent's Tower of Saviors strategy response.\n"
        "Use ONLY the Verified Ground-Truth Dossier below. Do NOT rely on memory.\n\n"
        f"## Task Prompt\n{task['user_prompt']}\n\n"
        f"## Verified Stage Data ({stage['en_name']} / {stage['zh_name']})\n"
        f"```json\n{json.dumps(stage, ensure_ascii=False, indent=2)}\n```\n\n"
        f"## Verified Team Card Data\n"
        f"```json\n{json.dumps(relevant_cards, ensure_ascii=False, indent=2)}\n```\n\n"
        f"## Hard-Fail Conditions (any violation => score 0)\n"
        f"{json.dumps(task['hard_fail_conditions'], indent=2)}\n\n"
        f"## Candidate Agent Response\n{agent_prose_response}\n\n"
        "Return strict JSON: {\"passed\": bool, \"fatal_blunders\": [str], \"checklist\": {str: bool}, \"reasoning\": str}"
    )

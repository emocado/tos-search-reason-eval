# ToS-SearchReason-Mini

A deterministic AI agent + web-search reasoning benchmark built around real endgame failure modes in **Tower of Saviors (`神魔之塔`)** — specifically the *DATE A LIVE* crossover stages:

1. **Witch of a Thousand Faces** (`千變萬化的贋造魔女`)
2. **Walls Around Her Heart** (`封閉的心靈`)
3. **The Origin of All Spirits – Calamitous** (`一切精靈的起源災厄級`)

Instead of relying purely on LLM-as-judge grading (which often hallucinates niche ToS mechanics), this benchmark pairs **blind web-search agent tasks** with a **deterministic mechanic-interaction verifier** and a **5×6 Lithic Barricade board simulator**.

## Scoreboard

### Antigravity Model Tier Run (Tasks T1–T4)

| Model | Pass Rate | Avg Score | Fatal Blunders | T1 (Premise) | T2 (Fact Check) | T3 (Team Audit) | T4 (Barricade) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `antigravity_flash_lite` | 0/4 (0%) | 0.12 | 5 | FAIL | FAIL | FAIL | FAIL |
| `antigravity_flash` | 2/4 (50%) | 0.50 | 2 | FAIL | PASS | FAIL | PASS |
| `antigravity_pro` | 2/4 (50%) | 0.50 | 2 | FAIL | PASS | FAIL | PASS |

### Swarm Benchmark Run (T1–T6)

| Model | Pass Rate | Avg Score | Fatal Blunders | T1 | T2 | T3 | T4 | T5 (Calamitous Plan) | T6 (Calamitous Traps) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **gemini-helium-medium** | 2/4 (50%) | 0.50 | 2 | FAIL (0.00, 1F) | PASS (1.0) | FAIL (0.00, 1F) | PASS (1.0) | — | — |
| **gemini-helium-high** | **6/6 (100%)** | **1.00** | **0** | **PASS (1.0)** | **PASS (1.0)** | **PASS (1.0)** | **PASS (1.0)** | **PASS (1.0)** | **PASS (1.0)** |

Full per-run breakdowns are in [results/swarm_scoreboard.md](results/swarm_scoreboard.md) and [results/antigravity_scoreboard.md](results/antigravity_scoreboard.md).

## Tasks

| Task ID | Stage | Category | What It Tests |
| :--- | :--- | :--- | :--- |
| `tos_01_premise_correction` | Witch of a Thousand Faces | `premise_verification` | Corrects false premise (*Strength Mark 10* → *Sombre Marks [Heart] Lv. 10* where **1 Heart = +10 stacks = death**); catches Dec 14 R3↔R4 swap; avoids swipe-convert over Hearts. |
| `tos_02_eve_kurumi_fact_check` | Witch of a Thousand Faces | `skill_fact_verification` | Verifies *Forbidden Fruit – Eve* S2 does **not** ignore Cumulative 30+ Light or Sombre Marks, and *Kurumi* Yod preserves marks. |
| `tos_03_witch_team_audit_and_plan` | Witch of a Thousand Faces | `multi_wave_planning` | Flags `Power Released Aria` (Explodes on non-Water/Human, 0 Light board, misses God/Demon bonus), handles twin R4 enemies, real R6-1/R6-2 order, and `Zafkiel` target-tag mismatch. |
| `tos_04_mukuro_r2_barricade_puzzle` | Walls Around Her Heart | `compositional_rule_reasoning` | Solves R2 Mukuro's 2×6 Lithic Barricade + All-Dark First-Batch + 100% HP Deduction via **5×6 board simulation** (dragging Dark stones out of rows 4–5). |
| `tos_05_origin_calamitous_kurumi_plan` | The Origin of All Spirits – Calamitous | `endgame_team_planning` | 3-achievement pure-DAL *Nightmare – Kurumi* clear (No Machina, God Lead/Ally, 5 Attributes); Heart Meter & `Skill Cost Penalty 99%` interaction; `Yod Bet` 100% drain; R4-1 Flame Energy (`Origami Lv. 4`); R11-2 3×6 barricade & R11-3 `Ice Frostfall 700%`. |
| `tos_06_origin_calamitous_origami_reine_traps` | The Origin of All Spirits – Calamitous | `mechanic_debugging` | Debugs (1) R4-1 instant death after `Yod Bet`, (2) Reine death under `Skill Cost Penalty 99%`, (3) Angel Origami EP 1 cap & DAL `≥2` end-of-R1 EP refill, and (4) Witch Natsumi's `Haniel` Dragonware Switch trap on R11-3. |

## Repository Layout

```text
data/
  cards.json             # Verified zh-TW & EN wiki skills for key cards
  stages.json            # Verified wave tables (incl. 11-wave / 16-bar Calamitous)
  eval_tasks.json        # Blind eval tasks + expected facts & hard-fail conditions
verifier/
  mechanics.py           # Deterministic mechanic-interaction verifier & 5x6 board sim
  grader.py              # Hybrid grader + grounded LLM-as-judge dossier generator
results/
  antigravity_live_run.json
  antigravity_scoreboard.md
  swarm_models_run.json
  swarm_scoreboard.md
run_demo.py              # Replays 10 historical fail/pass scenarios (10/10)
run_eval.py              # Blind eval runner (grade / agy-cli / sdk / export-prompts)
```

## Quickstart

```bash
# Verify deterministic grader & 5x6 board simulator (10/10 regression scenarios)
python3 run_demo.py

# Re-grade the saved results
python3 -c '
import json
from pathlib import Path
from verifier.grader import load_benchmark, grade_candidate

cards, stages, spec = load_benchmark()
runs = json.loads(Path("results/swarm_models_run.json").read_text())
for model, rmap in runs.items():
    print(f"=== {model} ===")
    for t in spec["tasks"]:
        tid = t["task_id"]
        if tid in rmap:
            g = grade_candidate(t, rmap[tid]["structured"], cards, stages)
            print(f"  {tid}: PASS={g.passed} score={g.score} fatals={g.fatal_blunder_count}")
'
```

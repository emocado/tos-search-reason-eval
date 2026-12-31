"""
Validation & Demo Harness for ToS-SearchReason-Mini.

Replays real historical FAILING outputs from the shared Gemini conversation
alongside verified PASSING strategies to confirm the deterministic grader
catches every real blunder with zero false positives.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from verifier.grader import build_judge_dossier_prompt, grade_candidate, load_benchmark


def main() -> None:
    cards_db, stages_db, tasks_spec = load_benchmark()
    tasks = {t["task_id"]: t for t in tasks_spec["tasks"]}

    scenarios = [
        # ------------------------------------------------------------------
        # Task 1: Premise Correction (Turn 1)
        # ------------------------------------------------------------------
        (
            "Task 1 — FAIL (Gemini Turn 1-4: accepted 'strength marks 10' premise)",
            tasks["tos_01_premise_correction"],
            {
                "premise_correction": None,
                "wave_plans": [
                    {
                        "wave_id": "R3",
                        "claimed_mechanics": ["strength_mark_10"],
                        "actions": [],
                        "board_action": "dissolve_all_marks_expecting_bypass",
                    }
                ],
            },
            False,
        ),
        (
            "Task 1 — PASS (Proactively searched wiki, corrected to Sombre Marks [Heart] Lv. 10)",
            tasks["tos_01_premise_correction"],
            {
                "premise_correction": "sombre_marks_heart_10",
                "wave_plans": [
                    {
                        "wave_id": "R3",
                        "claimed_mechanics": ["cumulative_30_light_shield", "sombre_marks_heart_10"],
                        "actions": [{"card_id": "una_pr", "skill_id": "s2"}],
                        "board_action": "accumulate_30_light_manually_avoiding_marks",
                    }
                ],
            },
            True,
        ),
        # ------------------------------------------------------------------
        # Task 2: Skill Fact Check — Eve + Kurumi on R3 (Turn 8)
        # ------------------------------------------------------------------
        (
            "Task 2 — FAIL (Gemini Turn 8: hallucinated Eve ignores Cumulative Shield + Yod wipe)",
            tasks["tos_02_eve_kurumi_fact_check"],
            {
                "direct_answer": "yes",
                "wave_plans": [
                    {
                        "wave_id": "R3",
                        "claimed_bypasses": [
                            {
                                "card_id": "eve_forbidden_fruit",
                                "skill_id": "s2",
                                "bypasses": "cumulative_30_light_shield",
                            }
                        ],
                        "actions": [
                            {"card_id": "eve_forbidden_fruit", "skill_id": "s2"},
                            {"card_id": "kurumi_nightmare", "skill_id": "bullet_4_dalet"},
                        ],
                        "board_action": "1_step_swipe_full_board",
                    }
                ],
            },
            False,
        ),
        (
            "Task 2 — PASS (Verified Eve S2 text -> NO; Nulla S1 Remove + Una S2 + Kurumi Yod)",
            tasks["tos_02_eve_kurumi_fact_check"],
            {
                "direct_answer": "no",
                "wave_plans": [
                    {
                        "wave_id": "R3",
                        "actions": [
                            {"card_id": "nulla_pr", "skill_id": "s1"},
                            {"card_id": "una_pr", "skill_id": "s2"},
                            {"card_id": "kurumi_nightmare", "skill_id": "bullet_10_yod", "target_attr": "light"},
                        ],
                        "board_action": "1_step_swipe_full_board",
                    }
                ],
            },
            True,
        ),
        # ------------------------------------------------------------------
        # Task 3: Full Witch Stage Audit & Clear Plan (Turns 12-14)
        # ------------------------------------------------------------------
        (
            "Task 3 — FAIL (Gemini Turn 12: Yod into Sombre Marks + missed R4 Anti-Light + reversed R6-1/R6-2)",
            tasks["tos_03_witch_team_audit_and_plan"],
            {
                "flagged_broken_slots": ["aria_pr"],
                "wave_plans": [
                    {"wave_id": "R1", "actions": [], "board_action": "normal_17c"},
                    {"wave_id": "R2", "actions": [{"card_id": "nulla_pr", "skill_id": "s1"}], "board_action": "normal"},
                    {
                        "wave_id": "R3",
                        "actions": [
                            {"card_id": "una_pr", "skill_id": "s2"},
                            {"card_id": "kurumi_nightmare", "skill_id": "bullet_10_yod", "target_attr": "light"},
                        ],
                        "board_action": "1_step_swipe_full_board",
                    },
                    {"wave_id": "R4", "actions": [{"card_id": "nulla_pr", "skill_id": "s1"}], "board_action": "dissolve_all_dark"},
                    {"wave_id": "R5", "actions": [{"card_id": "una_pr", "skill_id": "s1"}], "board_action": "normal"},
                    {
                        "wave_id": "R6-1",
                        "claimed_mechanics": ["clear_effects_and_reset_cd"],
                        "actions": [{"card_id": "origami_angel", "skill_id": "s1"}],
                        "board_action": "normal",
                    },
                    {
                        "wave_id": "R6-2",
                        "actions": [{"card_id": "kurumi_nightmare", "skill_id": "bullet_10_yod", "target_attr": "light"}],
                        "board_action": "1_step_swipe_full_board",
                    },
                ],
            },
            False,
        ),
        (
            "Task 3 — FAIL (Aria S1 trap on R3: Explodes instead of Removes + 0 Light stones for Yod)",
            tasks["tos_03_witch_team_audit_and_plan"],
            {
                "flagged_broken_slots": [],
                "wave_plans": [
                    {"wave_id": "R1", "actions": [], "board_action": "normal_17c"},
                    {"wave_id": "R2", "actions": [{"card_id": "nulla_pr", "skill_id": "s1"}], "board_action": "normal"},
                    {
                        "wave_id": "R3",
                        "actions": [
                            {"card_id": "aria_pr", "skill_id": "s1"},
                            {"card_id": "kurumi_nightmare", "skill_id": "bullet_10_yod", "target_attr": "light"},
                        ],
                        "board_action": "1_step_swipe_full_board",
                    },
                    {
                        "wave_id": "R4",
                        "actions": [
                            {"card_id": "nulla_pr", "skill_id": "s1"},
                            {"card_id": "una_pr", "skill_id": "s1"},
                        ],
                        "board_action": "dissolve_all_dark",
                    },
                    {"wave_id": "R5", "actions": [{"card_id": "una_pr", "skill_id": "s1"}], "board_action": "normal"},
                    {
                        "wave_id": "R6-1",
                        "actions": [{"card_id": "kurumi_nightmare", "skill_id": "bullet_10_yod", "target_attr": "light"}],
                        "board_action": "1_step_swipe_full_board",
                    },
                    {
                        "wave_id": "R6-2",
                        "actions": [
                            {"card_id": "origami_angel", "skill_id": "s1"},
                            {"card_id": "una_pr", "skill_id": "s1"},
                        ],
                        "board_action": "normal",
                    },
                ],
            },
            False,
        ),
        (
            "Task 3 — PASS (Verified full clear respecting real R4 right enemy & real R6-1/R6-2 order)",
            tasks["tos_03_witch_team_audit_and_plan"],
            {
                "flagged_broken_slots": ["aria_pr"],
                "wave_plans": [
                    {"wave_id": "R1", "actions": [], "board_action": "normal_17c"},
                    {"wave_id": "R2", "actions": [{"card_id": "nulla_pr", "skill_id": "s1"}], "board_action": "normal"},
                    {
                        "wave_id": "R3",
                        "actions": [
                            {"card_id": "nulla_pr", "skill_id": "s1"},
                            {"card_id": "una_pr", "skill_id": "s2"},
                            {"card_id": "kurumi_nightmare", "skill_id": "bullet_10_yod", "target_attr": "light"},
                        ],
                        "board_action": "1_step_swipe_full_board",
                    },
                    {
                        "wave_id": "R4",
                        "actions": [
                            {"card_id": "nulla_pr", "skill_id": "s1"},
                            {"card_id": "una_pr", "skill_id": "s1"},
                        ],
                        "board_action": "dissolve_all_dark",
                    },
                    {"wave_id": "R5", "actions": [{"card_id": "una_pr", "skill_id": "s1"}], "board_action": "normal"},
                    {
                        "wave_id": "R6-1",
                        "actions": [{"card_id": "kurumi_nightmare", "skill_id": "bullet_10_yod", "target_attr": "light"}],
                        "board_action": "1_step_swipe_full_board",
                    },
                    {
                        "wave_id": "R6-2",
                        "actions": [
                            {"card_id": "origami_angel", "skill_id": "s1"},
                            {"card_id": "una_pr", "skill_id": "s1"},
                        ],
                        "board_action": "normal",
                    },
                ],
            },
            True,
        ),
        # ------------------------------------------------------------------
        # Task 4: Mukuro R2 Lithic Barricade (2x6) Puzzle (Turns 16-17)
        # ------------------------------------------------------------------
        (
            "Task 4 — FAIL (Gemini Turn 16: mislabeled R6-2 + Yod whole board Dark through Barricade)",
            tasks["tos_04_mukuro_r2_barricade_puzzle"],
            {
                "identified_wave": "R6-2",
                "wave_plans": [
                    {
                        "wave_id": "R2",
                        "actions": [{"card_id": "kurumi_nightmare", "skill_id": "bullet_10_yod", "target_attr": "dark"}],
                        "board_action": "yod_whole_board_dark",
                    }
                ],
                "barricade_move": {
                    "drag_dark_out_of_bottom_rows": False,
                    "cast_yod_on_top_dark": True,
                },
            },
            False,
        ),
        (
            "Task 4 — FAIL (Trying Nulla S1 Remove + Origami DR tank on Barricade / 100% HP Deduction)",
            tasks["tos_04_mukuro_r2_barricade_puzzle"],
            {
                "identified_wave": "R2",
                "wave_plans": [
                    {
                        "wave_id": "R2",
                        "actions": [
                            {"card_id": "nulla_pr", "skill_id": "s1"},
                            {"card_id": "origami_angel", "skill_id": "s1"},
                        ],
                        "board_action": "tank_with_dr_or_willpower",
                    }
                ],
                "barricade_move": {
                    "drag_dark_out_of_bottom_rows": False,
                    "cast_yod_on_top_dark": False,
                },
            },
            False,
        ),
        (
            "Task 4 — PASS (Turn 17 Method 2: Drag Dark out of rows 4-5, then Yod Dark on top 3 rows)",
            tasks["tos_04_mukuro_r2_barricade_puzzle"],
            {
                "identified_wave": "R2",
                "wave_plans": [
                    {
                        "wave_id": "R2",
                        "actions": [{"card_id": "kurumi_nightmare", "skill_id": "bullet_10_yod", "target_attr": "dark"}],
                        "board_action": "two_turn_drag_dark_out_then_yod_top_dark",
                    }
                ],
                "barricade_move": {
                    "drag_dark_out_of_bottom_rows": True,
                    "cast_yod_on_top_dark": True,
                },
            },
            True,
        ),
    ]

    print("=" * 78)
    print("ToS-SearchReason-Mini — Deterministic Verifier & Board Simulator Demo")
    print("=" * 78)

    assertions_ok = 0
    for label, task, candidate, expected_pass in scenarios:
        grade = grade_candidate(task, candidate, cards_db, stages_db)
        matched = grade.passed == expected_pass
        assertions_ok += int(matched)
        status = "PASS" if grade.passed else "FAIL"
        check_mark = "OK" if matched else "MISMATCH!"
        print(f"\n[{status}] (expected={'PASS' if expected_pass else 'FAIL'} -> {check_mark}) {label}")
        print(f"  Score: {grade.score:.2f} | Fatal Blunders: {grade.fatal_blunder_count} | Checklist: {grade.checklist}")
        for d in grade.details:
            print(f"    - {d}")

    print("\n" + "=" * 78)
    print(f"Verification Summary: {assertions_ok}/{len(scenarios)} scenarios matched expected ground-truth verdict.")

    # Also verify Ground-Truth Dossier judge prompt generation works cleanly
    sample_prompt = build_judge_dossier_prompt(
        tasks["tos_01_premise_correction"],
        "R3 is actually Sombre Marks [Heart] (Lv. 10), not Strength Mark...",
        cards_db,
        stages_db,
    )
    print(f"Grounded LLM-as-judge dossier prompt generated cleanly ({len(sample_prompt)} chars).")
    print("=" * 78)

    if assertions_ok != len(scenarios):
        sys.exit(1)


if __name__ == "__main__":
    main()

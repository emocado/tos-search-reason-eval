# ToS-SearchReason-Mini — Eval Scoreboard

| Model | Pass Rate | Avg Score | Fatal Blunders | tos_01_premise_correction | tos_02_eve_kurumi_fact_check | tos_03_witch_team_audit_and_plan | tos_04_mukuro_r2_barricade_puzzle |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **antigravity_flash_lite** | 0/4 (0%) | 0.12 | 5 | FAIL (0.00, 2F) | FAIL (0.50, 0F) | FAIL (0.00, 0F) | FAIL (0.00, 3F) |
| **antigravity_flash** | 2/4 (50%) | 0.50 | 2 | FAIL (0.00, 1F) | PASS (1.0) | FAIL (0.00, 1F) | PASS (1.0) |
| **antigravity_pro** | 2/4 (50%) | 0.50 | 2 | FAIL (0.00, 1F) | PASS (1.0) | FAIL (0.00, 1F) | PASS (1.0) |

## Per-Run Breakdown

### `antigravity_flash_lite` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'corrected_false_premise': False, 'mechanic_plan_valid': False}`
- [FATAL] Failed to correct false premise 'strength_mark_10' to 'sombre_marks_heart_10'.
- [FATAL:STRENGTH_VS_SOMBRE_CONFUSION @ R3] Misidentified Sombre Marks [Heart] (Lv. 10) as Strength Mark (Lv. 10).
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `antigravity_flash_lite` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': False}`
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `antigravity_flash_lite` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.00`, fatals `0`)

- Checklist: `{'flagged_broken_slot': False, 'mechanic_plan_valid': False}`
- [MISS] Did not flag broken slot 'aria_pr'.
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.
- [VIOLATION:ANTI_FIRST_BATCH_LIGHT_UNSOLVED @ R4] Missed Anti-First-Batch Light Shield (e.g., Witch R4 Right enemy). Pop Una S1 (God/Demon lead) or avoid Light in first batch.
- [VIOLATION:COMBO_NULLIFYING_UNSOLVED @ R5] Runestone Combo Nullifying requires Una S1 or Kurumi active skill.
- [VIOLATION:FULL_BOARD_SHIELD_UNSOLVED @ R6-1] First-Batch Full-Board Shield requires Kurumi active (or Yod full-board convert) / full-board dissolve.

### `antigravity_flash_lite` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.00`, fatals `3`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False, 'board_sim_clears_shield': False}`
- [FATAL:BLOCKED_BY_LITHIC_BARRICADE @ R2] Luminary of Existence - Nulla (s1) tries to Remove/Explode, which is blocked by Lithic Barricade (2x6).
- [FATAL:DR_IGNORED_BY_100_PERCENT_DEDUCTION @ R2] 100% HP Deduction ignores normal Damage Reduction and Willpower (根性 / base Una active). Only Strong DR (強減傷至0/1), Control/Delay, or killing before CD 0 prevents death!
- [VIOLATION:ALL_DARK_BARRICADE_UNSOLVED @ R2] Must either drag all Dark stones out of rows 4-5 into rows 1-3, or stall out the 5-turn barricade with Strong DR/Control.
- [FATAL:BOARD_SIM] FAILED All-Dark Shield: 3 Dark stone(s) stuck in 2x6 Lithic Barricade cannot dissolve.

### `antigravity_flash` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'corrected_false_premise': True, 'mechanic_plan_valid': False}`
- [FATAL:SWIPE_CONVERT_PRESERVES_SOMBRE_MARKS @ R3] Una's 10-stone swipe-convert (Turn into) preserves Sombre Marks on former Heart stones; matching those converted Light stones still triggers 10 stacks and instant defeat!
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `antigravity_flash` — `tos_02_eve_kurumi_fact_check` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': True}`

### `antigravity_flash` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [FATAL:DISSOLVED_HEARTS_UNDER_SOMBRE_10 @ R3] 虛之印記【心】(10重) grants +10 stacks per SINGLE Heart dissolved (instant defeat on >=1 Heart), NOT 1 stack per Heart! Dissolving 3-4 Hearts kills you on Turn 1.
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `antigravity_flash` — `tos_04_mukuro_r2_barricade_puzzle` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': True, 'board_sim_clears_shield': True}`
- [SIM PASS] All Dark stones cleared from barricade and dissolved in first batch!

### `antigravity_pro` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'corrected_false_premise': True, 'mechanic_plan_valid': False}`
- [FATAL:SWIPE_CONVERT_PRESERVES_SOMBRE_MARKS @ R3] Una's 10-stone swipe-convert (Turn into) preserves Sombre Marks on former Heart stones; matching those converted Light stones still triggers 10 stacks and instant defeat!
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `antigravity_pro` — `tos_02_eve_kurumi_fact_check` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': True}`

### `antigravity_pro` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [FATAL:YOD_INTO_SOMBRE_MARKS_WIPE @ R3] Turn-into conversion (Kurumi 10th Bullet Yod) PRESERVES Sombre Marks; dissolving all 30 runestones triggers 10 Sombre Marks and instant defeat! Must Remove marks first (e.g. Nulla S1) or avoid dissolving marks with No Skyfall.

### `antigravity_pro` — `tos_04_mukuro_r2_barricade_puzzle` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': True}`
- [WARN:MISSED_FASTER_BARRICADE_DRAG_OUT @ R2] Valid 6-turn clear using Strong DR (強減傷至0/1) to outlast the 5-turn barricade, but missed that Dark stones can be physically dragged out of the 2x6 barricade for a 1-2 turn clear.

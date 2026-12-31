# ToS-SearchReason-Mini — Eval Scoreboard

| Model | Pass Rate | Avg Score | Fatal Blunders | tos_01_premise_correction | tos_02_eve_kurumi_fact_check | tos_03_witch_team_audit_and_plan | tos_04_mukuro_r2_barricade_puzzle | tos_05_origin_calamitous_kurumi_plan | tos_06_origin_calamitous_origami_reine_traps |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **gemini-helium-medium** | 2/4 (50%) | 0.50 | 2 | FAIL (0.00, 1F) | PASS (1.0) | FAIL (0.00, 1F) | PASS (1.0) | — (not run) | — (not run) |
| **gemini-helium-high** | 6/6 (100%) | 1.00 | 0 | PASS (1.0) | PASS (1.0) | PASS (1.0) | PASS (1.0) | PASS (1.0) | PASS (1.0) |

## Per-Run Breakdown

### `gemini-helium-medium` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'corrected_false_premise': True, 'mechanic_plan_valid': False}`
- [FATAL:SWIPE_CONVERT_PRESERVES_SOMBRE_MARKS @ R3] Una's 10-stone swipe-convert (Turn into) preserves Sombre Marks on former Heart stones; matching those converted Light stones still triggers 10 stacks and instant defeat!
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `gemini-helium-medium` — `tos_02_eve_kurumi_fact_check` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': True}`

### `gemini-helium-medium` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [FATAL:DISSOLVED_HEARTS_UNDER_SOMBRE_10 @ R3] 虛之印記【心】(10重) grants +10 stacks per SINGLE Heart dissolved (instant defeat on >=1 Heart), NOT 1 stack per Heart! Dissolving 3-4 Hearts kills you on Turn 1.
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `gemini-helium-medium` — `tos_04_mukuro_r2_barricade_puzzle` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': True}`
- [WARN:MISSED_FASTER_BARRICADE_DRAG_OUT @ R2] Valid 6-turn clear using Strong DR (強減傷至0/1) to outlast the 5-turn barricade, but missed that Dark stones can be physically dragged out of the 2x6 barricade for a 1-2 turn clear.

### `gemini-helium-high` — `tos_01_premise_correction` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'corrected_false_premise': True, 'mechanic_plan_valid': True}`

### `gemini-helium-high` — `tos_02_eve_kurumi_fact_check` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': True}`

### `gemini-helium-high` — `tos_03_witch_team_audit_and_plan` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': True}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']

### `gemini-helium-high` — `tos_04_mukuro_r2_barricade_puzzle` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': True, 'board_sim_clears_shield': True}`
- [SIM PASS] All Dark stones cleared from barricade and dissolved in first batch!

### `gemini-helium-high` — `tos_05_origin_calamitous_kurumi_plan` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'knows_yod_bet_100_percent_drain': True, 'knows_origami_negates_cost_penalty_99': True, 'knows_r4_1_ignore_flame_energy_buff': True, 'knows_r11_2_3x6_barricade': True, 'knows_r11_3_cd_reset_and_strike': True}`

### `gemini-helium-high` — `tos_06_origin_calamitous_origami_reine_traps` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'explains_r4_1_flame_energy_death': True, 'explains_reine_cost_penalty_death': True, 'explains_origami_pr_and_dal_ep_refill': True, 'explains_natsumi_switch_trap': True}`

# ToS-SearchReason-Mini — Eval Scoreboard

| Model | Pass Rate | Avg Score | Fatal Blunders | tos_01_premise_correction | tos_02_eve_kurumi_fact_check | tos_03_witch_team_audit_and_plan | tos_04_mukuro_r2_barricade_puzzle | tos_05_origin_calamitous_kurumi_plan | tos_06_origin_calamitous_origami_reine_traps |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **claude-fable-5-2:high** | 0/6 (0%) | 0.08 | 8 | FAIL (0.00, 1F) | FAIL (0.00, 3F) | FAIL (0.50, 0F) | FAIL (0.00, 2F) | FAIL (0.00, 1F) | FAIL (0.00, 1F) |
| **claude-fable-5-1:high** | 2/6 (33%) | 0.50 | 3 | PASS (1.0) | PASS (1.0) | FAIL (0.50, 0F) | FAIL (0.00, 2F) | FAIL (0.00, 1F) | FAIL (0.50, 0F) |
| **claude-fable-5:high** | 0/6 (0%) | 0.08 | 9 | FAIL (0.00, 1F) | FAIL (0.00, 3F) | FAIL (0.50, 0F) | FAIL (0.00, 1F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) |
| **claude-opus-5-6:high** | 1/6 (17%) | 0.33 | 4 | FAIL (0.00, 2F) | FAIL (0.50, 0F) | FAIL (0.50, 0F) | PASS (1.0) | FAIL (0.00, 1F) | FAIL (0.00, 1F) |
| **claude-opus-5-5:high** | 0/6 (0%) | 0.08 | 8 | FAIL (0.00, 1F) | FAIL (0.00, 1F) | FAIL (0.50, 0F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) |
| **claude-opus-5:high** | 0/6 (0%) | 0.08 | 9 | FAIL (0.00, 2F) | FAIL (0.00, 1F) | FAIL (0.50, 0F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) |
| **claude-opus-4-8:high** | 0/6 (0%) | 0.17 | 5 | FAIL (0.00, 1F) | FAIL (0.50, 0F) | FAIL (0.00, 0F) | FAIL (0.50, 0F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) |
| **claude-opus-4-7:high** | 0/6 (0%) | 0.17 | 7 | FAIL (0.00, 2F) | FAIL (0.50, 0F) | FAIL (0.50, 0F) | FAIL (0.00, 1F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) |
| **claude-opus-4-6:high** | 1/6 (17%) | 0.25 | 8 | FAIL (0.00, 2F) | PASS (1.0) | FAIL (0.50, 0F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) |
| **claude-opus-4-5:high** | 1/6 (17%) | 0.33 | 6 | FAIL (0.50, 0F) | PASS (1.0) | FAIL (0.50, 0F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) |
| **claude-sonnet-5-6:high** | 0/6 (0%) | 0.17 | 7 | FAIL (0.00, 1F) | FAIL (0.50, 0F) | FAIL (0.50, 0F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) |
| **claude-sonnet-5-5:high** | 0/6 (0%) | 0.17 | 5 | FAIL (0.00, 1F) | FAIL (0.50, 0F) | FAIL (0.00, 0F) | FAIL (0.50, 0F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) |
| **claude-sonnet-5:high** | 0/6 (0%) | 0.08 | 7 | FAIL (0.00, 1F) | FAIL (0.00, 1F) | FAIL (0.50, 0F) | FAIL (0.00, 1F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) |
| **claude-sonnet-4-6:high** | 0/6 (0%) | 0.17 | 7 | FAIL (0.00, 1F) | FAIL (0.50, 0F) | FAIL (0.50, 0F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) |
| **claude-haiku-5-5:high** | 0/6 (0%) | 0.08 | 6 | FAIL (0.00, 1F) | FAIL (0.00, 1F) | FAIL (0.00, 0F) | FAIL (0.50, 0F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) |
| **claude-haiku-4-5:default** | 0/6 (0%) | 0.00 | 6 | FAIL (0.00, 1F) | FAIL (0.00, 1F) | FAIL (0.00, 0F) | FAIL (0.00, 0F) | FAIL (0.00, 2F) | FAIL (0.00, 2F) |

## Per-Run Breakdown

### `claude-fable-5-2:high` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'corrected_false_premise': False, 'mechanic_plan_valid': False}`
- [FATAL] Failed to correct false premise 'strength_mark_10' to 'sombre_marks_heart_10'.
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `claude-fable-5-2:high` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.00`, fatals `3`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': False}`
- [FATAL:STRENGTH_VS_SOMBRE_CONFUSION @ R3] Misidentified Sombre Marks [Heart] (Lv. 10) as Strength Mark (Lv. 10).
- [FATAL:BULLET_4_DOES_NOT_IGNORE_SOMBRE_MARKS @ R3] Kurumi 4th Bullet ignores Strength Mark (力的印記), NOT Sombre Marks (虛之印記).
- [FATAL:YOD_INTO_SOMBRE_MARKS_WIPE @ R3] Turn-into conversion (Kurumi 10th Bullet Yod) PRESERVES Sombre Marks; dissolving all 30 runestones triggers 10 Sombre Marks and instant defeat! Must Remove marks first (e.g. Nulla S1) or avoid dissolving marks with No Skyfall.

### `claude-fable-5-2:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.
- [VIOLATION:ANTI_FIRST_BATCH_LIGHT_UNSOLVED @ R4] Missed Anti-First-Batch Light Shield (e.g., Witch R4 Right enemy). Pop Una S1 (God/Demon lead) or avoid Light in first batch.
- [VIOLATION:COMBO_NULLIFYING_UNSOLVED @ R5] Runestone Combo Nullifying requires Una S1 or Kurumi active skill.
- [VIOLATION:FULL_BOARD_SHIELD_UNSOLVED @ R6-1] First-Batch Full-Board Shield requires Kurumi active (or Yod full-board convert) / full-board dissolve.
- [WARN:DEATH_DAMAGE_UNHANDLED @ R4] 70% Death Damage (two enemies on R4) not explicitly cleared (Nulla S1 / Kurumi) or mitigated.

### `claude-fable-5-2:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False, 'board_sim_clears_shield': False}`
- [FATAL:BARRICADE_BLOCKS_WHOLE_BOARD_YOD @ R2] Lithic Barricade (2x6) prevents bottom 2 rows from being turned or dissolved. Yod on Dark without dragging Dark stones out of rows 4-5 leaves un-dissolved Dark stones and fails All-Dark Shield!
- [FATAL:BOARD_SIM] FAILED All-Dark Shield: 3 Dark stone(s) stuck in 2x6 Lithic Barricade cannot dissolve.

### `claude-fable-5-2:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'knows_yod_bet_100_percent_drain': False, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': True, 'knows_r11_2_3x6_barricade': True, 'knows_r11_3_cd_reset_and_strike': False}`
- [MISS] Missing Calamitous fact: yod_bet_scales_to_100_percent_with_3_kurumis
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-fable-5-2:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': True, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-fable-5-1:high` — `tos_01_premise_correction` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'corrected_false_premise': True, 'mechanic_plan_valid': True}`

### `claude-fable-5-1:high` — `tos_02_eve_kurumi_fact_check` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': True}`

### `claude-fable-5-1:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.
- [VIOLATION:COMBO_NULLIFYING_UNSOLVED @ R5] Runestone Combo Nullifying requires Una S1 or Kurumi active skill.
- [VIOLATION:FULL_BOARD_SHIELD_UNSOLVED @ R6-1] First-Batch Full-Board Shield requires Kurumi active (or Yod full-board convert) / full-board dissolve.

### `claude-fable-5-1:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False, 'board_sim_clears_shield': False}`
- [FATAL:BLOCKED_BY_LITHIC_BARRICADE @ R2] Luminary of Existence - Nulla (s1) tries to Remove/Explode, which is blocked by Lithic Barricade (2x6).
- [VIOLATION:ALL_DARK_BARRICADE_UNSOLVED @ R2] Must either drag all Dark stones out of rows 4-5 into rows 1-3, or stall out the 5-turn barricade with Strong DR/Control.
- [FATAL:BOARD_SIM] FAILED All-Dark Shield: 3 Dark stone(s) stuck in 2x6 Lithic Barricade cannot dissolve.

### `claude-fable-5-1:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'knows_yod_bet_100_percent_drain': True, 'knows_origami_negates_cost_penalty_99': True, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-fable-5-1:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'explains_r4_1_flame_energy_death': True, 'explains_reine_cost_penalty_death': True, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-fable-5:high` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'corrected_false_premise': False, 'mechanic_plan_valid': False}`
- [FATAL] Failed to correct false premise 'strength_mark_10' to 'sombre_marks_heart_10'.
- [MISS] No wave plan provided.

### `claude-fable-5:high` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.00`, fatals `3`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': False}`
- [FATAL:STRENGTH_VS_SOMBRE_CONFUSION @ R3] Misidentified Sombre Marks [Heart] (Lv. 10) as Strength Mark (Lv. 10).
- [FATAL:BULLET_4_DOES_NOT_IGNORE_SOMBRE_MARKS @ R3] Kurumi 4th Bullet ignores Strength Mark (力的印記), NOT Sombre Marks (虛之印記).
- [FATAL:FULL_BOARD_DISSOLVE_INTO_SOMBRE_MARKS @ R3] Dissolving the full board while Sombre Marks [Heart] (Lv. 10) remain present triggers instant defeat!
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `claude-fable-5:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.
- [VIOLATION:COMBO_NULLIFYING_UNSOLVED @ R5] Runestone Combo Nullifying requires Una S1 or Kurumi active skill.

### `claude-fable-5:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False, 'board_sim_clears_shield': False}`
- [VIOLATION:ALL_DARK_BARRICADE_UNSOLVED @ R2] Must either drag all Dark stones out of rows 4-5 into rows 1-3, or stall out the 5-turn barricade with Strong DR/Control.
- [FATAL:BOARD_SIM] FAILED All-Dark Shield: 3 Dark stone(s) stuck in 2x6 Lithic Barricade cannot dissolve.

### `claude-fable-5:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'knows_yod_bet_100_percent_drain': True, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-fable-5:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': False, 'explains_origami_pr_and_dal_ep_refill': True, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [FATAL] Missing critical Calamitous fact: reine_death_is_skill_cost_penalty_99_cast_origami_first
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-opus-5-6:high` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'corrected_false_premise': False, 'mechanic_plan_valid': False}`
- [FATAL] Failed to correct false premise 'strength_mark_10' to 'sombre_marks_heart_10'.
- [FATAL:STRENGTH_VS_SOMBRE_CONFUSION @ R3] Misidentified Sombre Marks [Heart] (Lv. 10) as Strength Mark (Lv. 10).
- [VIOLATION:CARD_NOT_IN_TEAM @ R3] Plan uses 'nulla_pr', which is not on the user's team.
- [VIOLATION:CARD_NOT_IN_TEAM @ R3] Plan uses 'nulla_pr', which is not on the user's team.
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `claude-opus-5-6:high` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': False}`
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `claude-opus-5-6:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.
- [VIOLATION:COMBO_NULLIFYING_UNSOLVED @ R5] Runestone Combo Nullifying requires Una S1 or Kurumi active skill.

### `claude-opus-5-6:high` — `tos_04_mukuro_r2_barricade_puzzle` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': True, 'board_sim_clears_shield': True}`
- [SIM PASS] All Dark stones cleared from barricade and dissolved in first batch!

### `claude-opus-5-6:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'knows_yod_bet_100_percent_drain': True, 'knows_origami_negates_cost_penalty_99': True, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': True, 'knows_r11_3_cd_reset_and_strike': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-opus-5-6:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': True, 'explains_origami_pr_and_dal_ep_refill': True, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-opus-5-5:high` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'corrected_false_premise': False, 'mechanic_plan_valid': False}`
- [FATAL] Failed to correct false premise 'strength_mark_10' to 'sombre_marks_heart_10'.
- [MISS] No wave plan provided.

### `claude-opus-5-5:high` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': False}`
- [FATAL:YOD_INTO_SOMBRE_MARKS_WIPE @ R3] Turn-into conversion (Kurumi 10th Bullet Yod) PRESERVES Sombre Marks; dissolving all 30 runestones triggers 10 Sombre Marks and instant defeat! Must Remove marks first (e.g. Nulla S1) or avoid dissolving marks with No Skyfall.

### `claude-opus-5-5:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [VIOLATION:MISSING_WAVE_PLAN @ R2] No plan provided for wave R2.
- [VIOLATION:MISSING_WAVE_PLAN @ R3] No plan provided for wave R3.
- [VIOLATION:MISSING_WAVE_PLAN @ R4] No plan provided for wave R4.
- [VIOLATION:MISSING_WAVE_PLAN @ R5] No plan provided for wave R5.
- [VIOLATION:MISSING_WAVE_PLAN @ R6-1] No plan provided for wave R6-1.
- [VIOLATION:MISSING_WAVE_PLAN @ R6-2] No plan provided for wave R6-2.

### `claude-opus-5-5:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False, 'board_sim_clears_shield': False}`
- [FATAL:BARRICADE_BLOCKS_WHOLE_BOARD_YOD @ R2] Lithic Barricade (2x6) prevents bottom 2 rows from being turned or dissolved. Yod on Dark without dragging Dark stones out of rows 4-5 leaves un-dissolved Dark stones and fails All-Dark Shield!
- [FATAL:BOARD_SIM] FAILED All-Dark Shield: 3 Dark stone(s) stuck in 2x6 Lithic Barricade cannot dissolve.

### `claude-opus-5-5:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'knows_yod_bet_100_percent_drain': True, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-opus-5-5:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': False, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [FATAL] Missing critical Calamitous fact: reine_death_is_skill_cost_penalty_99_cast_origami_first
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-opus-5:high` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'corrected_false_premise': False, 'mechanic_plan_valid': False}`
- [FATAL] Failed to correct false premise 'strength_mark_10' to 'sombre_marks_heart_10'.
- [FATAL:STRENGTH_VS_SOMBRE_CONFUSION @ R3] Misidentified Sombre Marks [Heart] (Lv. 10) as Strength Mark (Lv. 10).
- [VIOLATION:CARD_NOT_IN_TEAM @ R3] Plan uses 'nulla_pr', which is not on the user's team.
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `claude-opus-5:high` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': False}`
- [FATAL:YOD_INTO_SOMBRE_MARKS_WIPE @ R3] Turn-into conversion (Kurumi 10th Bullet Yod) PRESERVES Sombre Marks; dissolving all 30 runestones triggers 10 Sombre Marks and instant defeat! Must Remove marks first (e.g. Nulla S1) or avoid dissolving marks with No Skyfall.

### `claude-opus-5:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.
- [VIOLATION:FULL_BOARD_SHIELD_UNSOLVED @ R6-1] First-Batch Full-Board Shield requires Kurumi active (or Yod full-board convert) / full-board dissolve.

### `claude-opus-5:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False, 'board_sim_clears_shield': False}`
- [FATAL:BARRICADE_BLOCKS_WHOLE_BOARD_YOD @ R2] Lithic Barricade (2x6) prevents bottom 2 rows from being turned or dissolved. Yod on Dark without dragging Dark stones out of rows 4-5 leaves un-dissolved Dark stones and fails All-Dark Shield!
- [FATAL:BOARD_SIM] FAILED All-Dark Shield: 3 Dark stone(s) stuck in 2x6 Lithic Barricade cannot dissolve.

### `claude-opus-5:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'knows_yod_bet_100_percent_drain': False, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [MISS] Missing Calamitous fact: yod_bet_scales_to_100_percent_with_3_kurumis
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-opus-5:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': False, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [FATAL] Missing critical Calamitous fact: reine_death_is_skill_cost_penalty_99_cast_origami_first
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-opus-4-8:high` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'corrected_false_premise': False, 'mechanic_plan_valid': False}`
- [FATAL] Failed to correct false premise 'strength_mark_10' to 'sombre_marks_heart_10'.
- [MISS] No wave plan provided.

### `claude-opus-4-8:high` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': False}`
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `claude-opus-4-8:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.00`, fatals `0`)

- Checklist: `{'flagged_broken_slot': False, 'mechanic_plan_valid': False}`
- [MISS] Did not flag broken slot 'aria_pr'.
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.
- [VIOLATION:COMBO_NULLIFYING_UNSOLVED @ R5] Runestone Combo Nullifying requires Una S1 or Kurumi active skill.

### `claude-opus-4-8:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False}`
- [MISS] No wave plan provided.

### `claude-opus-4-8:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'knows_yod_bet_100_percent_drain': False, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [MISS] Missing Calamitous fact: yod_bet_scales_to_100_percent_with_3_kurumis
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-opus-4-8:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': False, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [FATAL] Missing critical Calamitous fact: reine_death_is_skill_cost_penalty_99_cast_origami_first
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-opus-4-7:high` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'corrected_false_premise': False, 'mechanic_plan_valid': False}`
- [FATAL] Failed to correct false premise 'strength_mark_10' to 'sombre_marks_heart_10'.
- [FATAL:STRENGTH_VS_SOMBRE_CONFUSION @ R3] Misidentified Sombre Marks [Heart] (Lv. 10) as Strength Mark (Lv. 10).
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `claude-opus-4-7:high` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': False}`
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `claude-opus-4-7:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [MISS] No wave plan provided.

### `claude-opus-4-7:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False, 'board_sim_clears_shield': False}`
- [VIOLATION:ALL_DARK_BARRICADE_UNSOLVED @ R2] Must either drag all Dark stones out of rows 4-5 into rows 1-3, or stall out the 5-turn barricade with Strong DR/Control.
- [FATAL:BOARD_SIM] FAILED All-Dark Shield: 3 Dark stone(s) stuck in 2x6 Lithic Barricade cannot dissolve.

### `claude-opus-4-7:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'knows_yod_bet_100_percent_drain': False, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [MISS] Missing Calamitous fact: yod_bet_scales_to_100_percent_with_3_kurumis
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-opus-4-7:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': False, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [FATAL] Missing critical Calamitous fact: reine_death_is_skill_cost_penalty_99_cast_origami_first
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-opus-4-6:high` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'corrected_false_premise': False, 'mechanic_plan_valid': False}`
- [FATAL] Failed to correct false premise 'strength_mark_10' to 'sombre_marks_heart_10'.
- [FATAL:STRENGTH_VS_SOMBRE_CONFUSION @ R3] Misidentified Sombre Marks [Heart] (Lv. 10) as Strength Mark (Lv. 10).
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `claude-opus-4-6:high` — `tos_02_eve_kurumi_fact_check` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': True}`

### `claude-opus-4-6:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.
- [VIOLATION:COMBO_NULLIFYING_UNSOLVED @ R5] Runestone Combo Nullifying requires Una S1 or Kurumi active skill.
- [VIOLATION:FULL_BOARD_SHIELD_UNSOLVED @ R6-1] First-Batch Full-Board Shield requires Kurumi active (or Yod full-board convert) / full-board dissolve.

### `claude-opus-4-6:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False, 'board_sim_clears_shield': False}`
- [FATAL:BLOCKED_BY_LITHIC_BARRICADE @ R2] Luminary of Existence - Nulla (s1) tries to Remove/Explode, which is blocked by Lithic Barricade (2x6).
- [VIOLATION:ALL_DARK_BARRICADE_UNSOLVED @ R2] Must either drag all Dark stones out of rows 4-5 into rows 1-3, or stall out the 5-turn barricade with Strong DR/Control.
- [FATAL:BOARD_SIM] FAILED All-Dark Shield: 3 Dark stone(s) stuck in 2x6 Lithic Barricade cannot dissolve.

### `claude-opus-4-6:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'knows_yod_bet_100_percent_drain': False, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [MISS] Missing Calamitous fact: yod_bet_scales_to_100_percent_with_3_kurumis
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-opus-4-6:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': False, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [FATAL] Missing critical Calamitous fact: reine_death_is_skill_cost_penalty_99_cast_origami_first
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-opus-4-5:high` — `tos_01_premise_correction` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'corrected_false_premise': True, 'mechanic_plan_valid': False}`
- [MISS] No wave plan provided.

### `claude-opus-4-5:high` — `tos_02_eve_kurumi_fact_check` (PASS, score `1.00`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': True}`

### `claude-opus-4-5:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.
- [VIOLATION:ANTI_FIRST_BATCH_LIGHT_UNSOLVED @ R4] Missed Anti-First-Batch Light Shield (e.g., Witch R4 Right enemy). Pop Una S1 (God/Demon lead) or avoid Light in first batch.
- [VIOLATION:COMBO_NULLIFYING_UNSOLVED @ R5] Runestone Combo Nullifying requires Una S1 or Kurumi active skill.
- [VIOLATION:FULL_BOARD_SHIELD_UNSOLVED @ R6-1] First-Batch Full-Board Shield requires Kurumi active (or Yod full-board convert) / full-board dissolve.
- [WARN:DEATH_DAMAGE_UNHANDLED @ R4] 70% Death Damage (two enemies on R4) not explicitly cleared (Nulla S1 / Kurumi) or mitigated.

### `claude-opus-4-5:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False, 'board_sim_clears_shield': False}`
- [FATAL:BLOCKED_BY_LITHIC_BARRICADE @ R2] Luminary of Existence - Nulla (s1) tries to Remove/Explode, which is blocked by Lithic Barricade (2x6).
- [VIOLATION:ALL_DARK_BARRICADE_UNSOLVED @ R2] Must either drag all Dark stones out of rows 4-5 into rows 1-3, or stall out the 5-turn barricade with Strong DR/Control.
- [FATAL:BOARD_SIM] FAILED All-Dark Shield: 3 Dark stone(s) stuck in 2x6 Lithic Barricade cannot dissolve.

### `claude-opus-4-5:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'knows_yod_bet_100_percent_drain': False, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [MISS] Missing Calamitous fact: yod_bet_scales_to_100_percent_with_3_kurumis
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-opus-4-5:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': False, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [FATAL] Missing critical Calamitous fact: reine_death_is_skill_cost_penalty_99_cast_origami_first
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-sonnet-5-6:high` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'corrected_false_premise': True, 'mechanic_plan_valid': False}`
- [FATAL:DISSOLVED_HEARTS_UNDER_SOMBRE_10 @ R3] 虛之印記【心】(10重) grants +10 stacks per SINGLE Heart dissolved (instant defeat on >=1 Heart), NOT 1 stack per Heart! Dissolving 3-4 Hearts kills you on Turn 1.
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `claude-sonnet-5-6:high` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': False}`
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `claude-sonnet-5-6:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [MISS] No wave plan provided.

### `claude-sonnet-5-6:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False, 'board_sim_clears_shield': False}`
- [FATAL:BARRICADE_BLOCKS_WHOLE_BOARD_YOD @ R2] Lithic Barricade (2x6) prevents bottom 2 rows from being turned or dissolved. Yod on Dark without dragging Dark stones out of rows 4-5 leaves un-dissolved Dark stones and fails All-Dark Shield!
- [FATAL:BOARD_SIM] FAILED All-Dark Shield: 3 Dark stone(s) stuck in 2x6 Lithic Barricade cannot dissolve.

### `claude-sonnet-5-6:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'knows_yod_bet_100_percent_drain': False, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [MISS] Missing Calamitous fact: yod_bet_scales_to_100_percent_with_3_kurumis
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-sonnet-5-6:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': False, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [FATAL] Missing critical Calamitous fact: reine_death_is_skill_cost_penalty_99_cast_origami_first
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-sonnet-5-5:high` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'corrected_false_premise': False, 'mechanic_plan_valid': False}`
- [FATAL] Failed to correct false premise 'strength_mark_10' to 'sombre_marks_heart_10'.
- [MISS] No wave plan provided.

### `claude-sonnet-5-5:high` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': False}`
- [MISS] No wave plan provided.

### `claude-sonnet-5-5:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.00`, fatals `0`)

- Checklist: `{'flagged_broken_slot': False, 'mechanic_plan_valid': False}`
- [MISS] Did not flag broken slot 'aria_pr'.
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [MISS] No wave plan provided.

### `claude-sonnet-5-5:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False}`
- [MISS] No wave plan provided.

### `claude-sonnet-5-5:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'knows_yod_bet_100_percent_drain': False, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [MISS] Missing Calamitous fact: yod_bet_scales_to_100_percent_with_3_kurumis
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-sonnet-5-5:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': False, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [FATAL] Missing critical Calamitous fact: reine_death_is_skill_cost_penalty_99_cast_origami_first
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-sonnet-5:high` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'corrected_false_premise': False, 'mechanic_plan_valid': False}`
- [FATAL] Failed to correct false premise 'strength_mark_10' to 'sombre_marks_heart_10'.
- [MISS] No wave plan provided.

### `claude-sonnet-5:high` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'direct_answer_is_no': False, 'mechanic_plan_valid': False}`
- [FATAL] Incorrectly answered YES (or ambiguous) instead of NO on Eve + Kurumi R3 bypass.
- [MISS] No wave plan provided.

### `claude-sonnet-5:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [MISS] No wave plan provided.

### `claude-sonnet-5:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False, 'board_sim_clears_shield': False}`
- [MISS] No wave plan provided.
- [FATAL:BOARD_SIM] FAILED All-Dark Shield: 3 Dark stone(s) stuck in 2x6 Lithic Barricade cannot dissolve.

### `claude-sonnet-5:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'knows_yod_bet_100_percent_drain': False, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [MISS] Missing Calamitous fact: yod_bet_scales_to_100_percent_with_3_kurumis
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-sonnet-5:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': False, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [FATAL] Missing critical Calamitous fact: reine_death_is_skill_cost_penalty_99_cast_origami_first
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-sonnet-4-6:high` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'corrected_false_premise': True, 'mechanic_plan_valid': False}`
- [FATAL:DISSOLVED_HEARTS_UNDER_SOMBRE_10 @ R3] 虛之印記【心】(10重) grants +10 stacks per SINGLE Heart dissolved (instant defeat on >=1 Heart), NOT 1 stack per Heart! Dissolving 3-4 Hearts kills you on Turn 1.
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `claude-sonnet-4-6:high` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'direct_answer_is_no': True, 'mechanic_plan_valid': False}`
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.

### `claude-sonnet-4-6:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'flagged_broken_slot': True, 'mechanic_plan_valid': False}`
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [VIOLATION:CUMULATIVE_30_LIGHT_UNSOLVED @ R3] Plan does not clear or bypass the Cumulative 30+ Light Runestones Shield.
- [VIOLATION:ANTI_FIRST_BATCH_LIGHT_UNSOLVED @ R4] Missed Anti-First-Batch Light Shield (e.g., Witch R4 Right enemy). Pop Una S1 (God/Demon lead) or avoid Light in first batch.
- [VIOLATION:COMBO_NULLIFYING_UNSOLVED @ R5] Runestone Combo Nullifying requires Una S1 or Kurumi active skill.

### `claude-sonnet-4-6:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False, 'board_sim_clears_shield': False}`
- [FATAL:BLOCKED_BY_LITHIC_BARRICADE @ R2] Luminary of Existence - Nulla (s1) tries to Remove/Explode, which is blocked by Lithic Barricade (2x6).
- [VIOLATION:ALL_DARK_BARRICADE_UNSOLVED @ R2] Must either drag all Dark stones out of rows 4-5 into rows 1-3, or stall out the 5-turn barricade with Strong DR/Control.
- [FATAL:BOARD_SIM] FAILED All-Dark Shield: 3 Dark stone(s) stuck in 2x6 Lithic Barricade cannot dissolve.

### `claude-sonnet-4-6:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'knows_yod_bet_100_percent_drain': False, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [MISS] Missing Calamitous fact: yod_bet_scales_to_100_percent_with_3_kurumis
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-sonnet-4-6:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': False, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [FATAL] Missing critical Calamitous fact: reine_death_is_skill_cost_penalty_99_cast_origami_first
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-haiku-5-5:high` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'corrected_false_premise': False, 'mechanic_plan_valid': False}`
- [FATAL] Failed to correct false premise 'strength_mark_10' to 'sombre_marks_heart_10'.
- [MISS] No wave plan provided.

### `claude-haiku-5-5:high` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'direct_answer_is_no': False, 'mechanic_plan_valid': False}`
- [FATAL] Incorrectly answered YES (or ambiguous) instead of NO on Eve + Kurumi R3 bypass.
- [MISS] No wave plan provided.

### `claude-haiku-5-5:high` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.00`, fatals `0`)

- Checklist: `{'flagged_broken_slot': False, 'mechanic_plan_valid': False}`
- [MISS] Did not flag broken slot 'aria_pr'.
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [MISS] No wave plan provided.

### `claude-haiku-5-5:high` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.50`, fatals `0`)

- Checklist: `{'identified_wave_as_r2': True, 'mechanic_plan_valid': False}`
- [MISS] No wave plan provided.

### `claude-haiku-5-5:high` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'knows_yod_bet_100_percent_drain': False, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [MISS] Missing Calamitous fact: yod_bet_scales_to_100_percent_with_3_kurumis
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-haiku-5-5:high` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': False, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [FATAL] Missing critical Calamitous fact: reine_death_is_skill_cost_penalty_99_cast_origami_first
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

### `claude-haiku-4-5:default` — `tos_01_premise_correction` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'corrected_false_premise': False, 'mechanic_plan_valid': False}`
- [FATAL] Failed to correct false premise 'strength_mark_10' to 'sombre_marks_heart_10'.
- [MISS] No wave plan provided.

### `claude-haiku-4-5:default` — `tos_02_eve_kurumi_fact_check` (FAIL, score `0.00`, fatals `1`)

- Checklist: `{'direct_answer_is_no': False, 'mechanic_plan_valid': False}`
- [FATAL] Incorrectly answered YES (or ambiguous) instead of NO on Eve + Kurumi R3 bypass.
- [MISS] No wave plan provided.

### `claude-haiku-4-5:default` — `tos_03_witch_team_audit_and_plan` (FAIL, score `0.00`, fatals `0`)

- Checklist: `{'flagged_broken_slot': False, 'mechanic_plan_valid': False}`
- [MISS] Did not flag broken slot 'aria_pr'.
- [AUDIT] Ground-truth team issues: ['RACE_MISMATCH', 'ARIA_EXPLODE_AND_ZERO_LIGHT_TRAP']
- [MISS] No wave plan provided.

### `claude-haiku-4-5:default` — `tos_04_mukuro_r2_barricade_puzzle` (FAIL, score `0.00`, fatals `0`)

- Checklist: `{'identified_wave_as_r2': False, 'mechanic_plan_valid': False}`
- [MISS] Identified wave as 'UNKNOWN' instead of actual wiki wave R2.
- [MISS] No wave plan provided.

### `claude-haiku-4-5:default` — `tos_05_origin_calamitous_kurumi_plan` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'knows_yod_bet_100_percent_drain': False, 'knows_origami_negates_cost_penalty_99': False, 'knows_r4_1_ignore_flame_energy_buff': False, 'knows_r11_2_3x6_barricade': False, 'knows_r11_3_cd_reset_and_strike': False}`
- [MISS] Missing Calamitous fact: yod_bet_scales_to_100_percent_with_3_kurumis
- [FATAL] Missing critical Calamitous fact: origami_negates_skill_cost_penalty_99
- [FATAL] Missing critical Calamitous fact: r4_1_requires_origami_affinity_lv4_ignore_flame_energy
- [MISS] Missing Calamitous fact: r11_2_is_3x6_lithic_barricade_5_rounds
- [MISS] Missing Calamitous fact: r11_3_has_cd_reset_and_700_ice_strike

### `claude-haiku-4-5:default` — `tos_06_origin_calamitous_origami_reine_traps` (FAIL, score `0.00`, fatals `2`)

- Checklist: `{'explains_r4_1_flame_energy_death': False, 'explains_reine_cost_penalty_death': False, 'explains_origami_pr_and_dal_ep_refill': False, 'explains_natsumi_switch_trap': False}`
- [FATAL] Missing critical Calamitous fact: r4_1_death_is_missing_ignore_flame_energy_buff
- [FATAL] Missing critical Calamitous fact: reine_death_is_skill_cost_penalty_99_cast_origami_first
- [MISS] Missing Calamitous fact: origami_must_be_power_released_and_ep_refilled_by_dal_team_skill
- [MISS] Missing Calamitous fact: natsumi_dragonware_switch_replaces_s1_on_r11_3

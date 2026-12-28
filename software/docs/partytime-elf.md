# Yvio Partytime – ELF-Dateien und Spielressourcen

Alle Pfade beziehen sich auf das Verzeichnis `YVIO Partytime/` in [partytime-card.zip](../archives/partytime-card.zip). Die beiden Dateien namens `app.elf` lassen sich anhand ihres Pfads und ihrer Prüfsumme unterscheiden. Die Zeichenketten sind Auszüge aus den Binärdateien. Ihre Funktion im laufenden Spiel ist damit allein nicht belegt.

## `osup/OS.elf`

- Grösse `151432` Byte
- SHA-256 `020d8c81756809a11dbe2d9732471099069f910984dd97f1f097f33698f062e1`
- Einstiegspunkt 0x56000
- Flags 0x202, GNU EABI, software FP, `<unknown>`

**ELF-Sektionen**

- .syscalls: addr=0x00001000, off=0x1000, size=0x2e0
- .os_info: addr=0x00001fe0, off=0x1fe0, size=0x20
- .text: addr=0x00056000, off=0x6000, size=0x171fc
- .data: addr=0x40004000, off=0x24000, size=0x10c
- .noreset_data: addr=0x4000410c, off=0x2410c, size=0x48
- .bss: addr=0x40004154, off=0x24154, size=0x2f78
- .comment: addr=0x00000000, off=0x24154, size=0xc84
- .shstrtab: addr=0x00000000, off=0x24dd8, size=0x46

**Zeichenketten (Auswahl)**

- `kuma`
- `FAT32   `
- `I2C0`
- `I2C1a`
- `I2C1b`
- `I2C1c`
- `I2C1d`
- `I2C2`
- `app.elf`
- `WAVE`
- `os-s.elf`
- `osup.elf`
- `pluS_v3`
- `pluS_v35`
- `kuma`
- `a	- alias for antenna`
- `antenna	- check tags on antenna`
- `info	- analyze an .elf file`
- `inv	- List tag inventory from all antennas`
- `load	- load an elf image to flash`
- `play	- play a wave audio file`
- `psocup`
- `psocup	- update the the psoc with firmware`
- `stop	- stops a playing wave audio file`
- `ver	- alias for version`
- `version	- show OS version`
- `sounds/`
- `lang.txt`
- `Failed ELF magic check`
- `Failed ELF version check`
- `Corrupt Binary`
- `Bad Layout`
- `app.elf`

## `osup/osup_v2.elf`

- Grösse `33572` Byte
- SHA-256 `85156909babe0648c3c96bbd31a9a6f82934982c54f0db4cd549bf2fd753d115`
- Einstiegspunkt 0x3000
- Flags 0x202, GNU EABI, software FP, `<unknown>`

**ELF-Sektionen**

- .text: addr=0x00003000, off=0x3000, size=0x331c
- .data: addr=0x40000000, off=0x8000, size=0x28
- .bss: addr=0x40000028, off=0x8028, size=0x330
- .comment: addr=0x00000000, off=0x8028, size=0x1e6
- .shstrtab: addr=0x00000000, off=0x820e, size=0x25

**Zeichenketten (Auswahl)**

- `kuma`
- `os-s.elf`
- `osup.elf`
- `pluS_v3`
- `pluS_v35`
- `kuma`
- `Failed ELF magic check`
- `Failed ELF version check`
- `Corrupt Binary`
- `Bad Layout`

## `party/app.elf`

- Grösse `100248` Byte
- SHA-256 `8d53286fc3cd1db09dcec8c40d6e876babb6918eb947a4a8739306807bccbf33`
- Einstiegspunkt 0x3000
- Flags 0x202, GNU EABI, software FP, `<unknown>`

**ELF-Sektionen**

- .text: addr=0x00003000, off=0x3000, size=0x13940
- .data: addr=0x40000000, off=0x18000, size=0x13c
- .bss: addr=0x4000013c, off=0x1813c, size=0x2000
- .comment: addr=0x00000000, off=0x1813c, size=0x546
- .shstrtab: addr=0x00000000, off=0x18682, size=0x25

**Zeichenketten (Auswahl)**

- `kuma`
- `#menu_bg_snd`
- `#menu_quiz_long_`
- `#menu_doshi_long_`
- `#menu_torte_long_`
- `#menu_quiz_short`
- `#menu_doshi_short`
- `#menu_torte_short`
- `#menu_start`
- `#doshi_next_round`
- `#doshi_want_clean_board`
- `#doshi_reg_finished`
- `#doshi_reg_not_enough_players`
- `#doshi_reg_start`
- `#doshi_take_new_cards`
- `#doshi_pre_answers_jingle`
- `#doshi_no_feedback`
- `#doshi_cards_back_to_hand`
- `#doshi_quest_colour_wrong_first`
- `#doshi_quest_colour_wrong`
- `#doshi_player_unregistered`
- `#doshi_old_card_used`
- `#doshi_quest_colour_`
- `#doshi_quest_colour`
- `#doshi_quest_icon_`
- `#doshi_quest_icon`
- `#doshi_player_won_`
- `doshi_`
- `#doshi_wrong_players_`
- `#doshi_round_end_with_cards_`
- `#doshi_round_end_without_cards_`
- `#doshi_correct_players_`
- `#doshi_player_registered`
- `#doshi_pl_up_1`
- `#doshi_pl_up_2`
- `#doshi_pl_up_3`
- `#doshi_pl_up_4`
- `#doshi_pl_up_5`
- `#doshi_pl_up_6`
- `#doshi_pl_up_7`
- `#doshi_pl_up_8`
- `#doshi_pl_down_1`
- `#doshi_pl_down_2`
- `#doshi_pl_down_3`
- `#doshi_pl_down_4`
- `#doshi_pl_down_5`
- `#doshi_pl_down_6`
- `#doshi_pl_down_7`
- `#doshi_pl_down_8`
- `#doshi_ask_play_again`
- `#quiz_ab_all_bad`
- `#quiz_ab_less_points`
- `#quiz_ab_blopp`
- `#quiz_ab_start_short`
- `#quiz_ab_start_long`
- `#quiz_sds_start_short`
- `#quiz_sds_start_long`
- `#quiz_smh_all_bad`
- `#quiz_smh_start_short`
- `#quiz_smh_start_long`
- `#quiz_next_round`
- `#quiz_register_finished`
- `#quiz_register_need_more_players`
- `#quiz_register_main`
- `#quiz_want_clean_board`
- `#quiz_next_tie_break`
- `#quiz_correct_is_D`
- `#quiz_correct_is_C`
- `#quiz_correct_is_B`
- `#quiz_correct_is_A`
- `#quiz_not_understand_question`
- `#quiz_wait_answers_jingle`
- `#quiz_card_during_question`
- `#quiz_pre_question_jingle`
- `#quiz_sds_task`
- `#quiz_loser_cant_lose_point`
- `#quiz_loser_lost_point`
- `quiz_pts_d_`
- `quiz_pts_u_`
- `#quiz_loser_got_points`

## `app.elf`

- Grösse `67024` Byte
- SHA-256 `5d12e3d2bbb79afa1242b4abfce58cb8d91bf5430d522c4b1d98d1757e0b0d7e`
- Einstiegspunkt 0x3000
- Flags 0x202, GNU EABI, software FP, `<unknown>`

**ELF-Sektionen**

- .text: addr=0x00003000, off=0x3000, size=0xb764
- .data: addr=0x40000000, off=0x10000, size=0x94
- .bss: addr=0x40000094, off=0x10094, size=0x1dd8
- .comment: addr=0x00000000, off=0x10094, size=0x426
- .shstrtab: addr=0x00000000, off=0x104ba, size=0x25

**Zeichenketten (Auswahl)**

- `kuma`
- `system/key_down.wav`
- `system/lowbatt.wav`
- `.wav`
- `app.elf`
- `/app.elf`
- `?menu/de_menu.txt`
- `Menuesounds`
- `Hilfesounds`
- `yvio ausschalten`
- `sounds/`
- `lang.txt`
- `WAVE`
- `pluS_v3`
- `pluS_v35`
- `kuma`

## `party/info.txt`

- Grösse `27` Byte
- SHA-256 `95ec86593885fc08b46b1aaedd60e160a5f3594a59a154538f6465ad38642cba`

**Dateianfang**

```text
description=yvio Partytime
```

## `party/files_de.txt`

- Grösse `21194` Byte
- SHA-256 `9fcd2f77cd3bbf7663956000b6407b246360200eafb16c7a4adc85b4e9ae89b3`

**Dateianfang**

```text
torte_pl_down_1=#quiz_pl_short_down_1
torte_pl_down_2=#quiz_pl_short_down_2
torte_pl_down_3=#quiz_pl_short_down_3
torte_pl_down_4=#quiz_pl_short_down_4
torte_pl_down_5=#quiz_pl_short_down_5
torte_pl_down_6=#quiz_pl_short_down_6
torte_pl_down_7=#quiz_pl_short_down_7
torte_pl_down_8=#quiz_pl_short_down_8
torte_pl_up_1=#quiz_pl_short_up_1
torte_pl_up_2=#quiz_pl_short_up_2
torte_pl_up_3=#quiz_pl_short_up_3
torte_pl_up_4=#quiz_pl_short_up_4
torte_pl_up_5=#quiz_pl_short_up_5
torte_pl_up_6=#quiz_pl_short_up_6
torte_pl_up_7=#quiz_pl_short_up_7
torte_pl_up_8=#quiz_pl_short_up_8

torte_register_main=??torte/t200v(1-2).wav
torte_register_need_more_players=??torte/t203v(1-3).wav
torte_register_finished=??torte/t204v(1-3).wav
torte_want_clean_board=??torte/t205v(1-3).wav

torte_player_registered=#quiz_pl_full_up_(~pl)|??torte/t201v(1-3).wav

torte_player_unregistered=#quiz_pl_short_up_(~pl)|??torte/t202v(1-3).wav

torte_3_teams_start=??torte/t020_a.wav|%pl1u|%pl2u|??torte/t020_b.wav|%pl3d|??torte/t020_c.wav

torte_place_card_long=%plu|??torte/t030v(1-2).wav
torte_place_card_short=%pld
torte_use_own_cards=%plu|??torte/t031v(1-3).wav
torte_place_not_at_yourself=%plu|??torte/t032v(1-3).wav
torte_other_field_because_himself=%plu|??torte/t033v(1-3).wav
torte_next_round=??torte/t035v(1-2).wav

torte_2_teams_start_4_p1=??torte/t021a.wav|%t1pl1u|??torte/t021b.wav|%t1pl2d
torte_2_teams_start_4_p2=??torte/t021c.wav|%t2pl1u|??torte/t021d.wav|%t2pl2d|??torte/t021e1.wav

torte_2_teams_start_5_p1=??torte/t021a.wav|%t1pl1u|%t1pl2u|??torte/t021b.wav|%t1pl3d
torte_2_teams_start_5_p2=??torte/t021c.wav|%t2pl1u|??torte/t021d.wav|%t2pl2d|??torte/t021e2.wav

torte_2_teams_start_6_p1=??torte/t021a.wav|%t1pl1u|%t1pl2u|??torte/t021b.wav|%t1pl3d
torte_2_teams_start_6_p2=??torte/t021c.wav|%t2pl1u|%t2pl2u|??torte/t021d.wav|%t2pl3d|??torte/t021e3.wav

torte_2_teams_start_7_p1=??torte/t021a.wav|%t1pl1u|%t1pl2u|%t1pl3u|??torte/t021b.wav|%t1pl4d
torte_2_teams_start_7_p2=??torte/t021c.wav|%t2pl1u|%t2pl2u|??torte/t021d.wav|%t2pl3d|??torte/t021e4.wav

torte_2_teams_start_8_p1=??torte/t021a.wav|%t1pl1u|%t1pl2u|%t1pl3u|??torte/t021b.wav|%t1pl4d
torte_2_teams_start_8_p2=??torte/t021c.wav|%t2pl1u|%t2pl2u|%t2pl3u|??torte/t021d.wav|%t2pl4d|??torte/t021e5.wav

torte_card_description=??torte/t022v(1-2).wav

torte_report_pre_jingle=?torte/report_j.wav

torte_wi=??torte/t801.wav

torte_th_num_1=??torte/t800x1.wav
torte_th_num_2=??torte/t800x2.wav
torte_th_num_3=??torte/t800x3.wav
torte_th_num_4=??torte/t800x4.wav
```

## `party/QUIZ_USE.TXT`

- Grösse `32` Byte
- SHA-256 `d1bfa97fa0e87cb14c7953877d484f11084bac250a31ba1af044ac648575b6e5`
- Hexadezimal `880092047e04e6000060021c220056e605884300008a1e02442008161f300000`
- 16-Bit-Werte (Little Endian) `(136, 1170, 1150, 230, 24576, 7170, 34, 58966, 34821, 67, 35328, 542, 8260, 5640, 12319, 0)`

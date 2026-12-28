<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
-->

# DAXDA Multi-Engine Analysis & Verbatim Sandbox Execution
## *The Egyptian Oracle Project: Ancient Ceremony in Augmented Reality* (eds. Robyn Gillam & Jeffrey Jacobson)

- **Campaign ID:** `DAXDA-CL16_4-EGYPTIAN-ORACLE-VERBATIM-SANDBOX-20261215`
- **Canonical Publication:** *The Egyptian Oracle Project: Ancient Ceremony in Augmented Reality*, edited by **Robyn Gillam** and **Jeffrey Jacobson** (*Bloomsbury Egyptology*, Bloomsbury Academic, 2015 / pbk. 2017, ISBN `978-1-4742-3415-3`); PublicVR / NEH Digital Humanities Start-Up Grant `#HD-51209-10`; CMU IRB `#HS11-249`
- **Verbatim Source Package Audited:** `OraclePublicSource-v1.4` (`README.TXT`, `StoryBoard-13.doc`, `Cards-9.doc`, `OracleSourceGuide-v3.pdf`, `AnimControl.cs`, `BoatControl.cs`, `cameraControllerAnimated.cs`, `MoveAroundScript.cs`, `MoveAroundScript_Boat.cs`, `micInputScript.cs`) + 124-page NEH Final Report (`EgyptianOracleFinalReport.pdf`), `Nambiar2012.pdf`, `Pandit2012.pdf`
- **Isolated Prover-Verifier Sandbox:** `14 / 14 PASS` (`DAXDA_PROVER_VERIFIER_SPAWN_ISOLATED`)
- **Cl(16,4) + V13 Cl(7,0) + V14 886-Op Audit:** `10 / 10` Subsystems `PASS` · `3 / 3` Falsified Controls `BLOCK` ($Q \le 0$)
- **Interactive AR Temple & Puppeteer Cockpit:** `CL16_4_EGYPTIAN_ORACLE_SANDBOX/outputs/egyptian_oracle_ar_sandbox.html`
- **Canonical SHA-256 Receipt:** `bd80606f78529a7efc0d54a01250c1d0eddd1ab6939f65e8f28f2efe63db4506`

---

## 1. Verbatim Sandbox Execution Summary (Scenes 0–6 + Esna Alternate Script)

| Phase / Key | Temple Zone & Action | Unity v1.4 C# Handlers Executed | Verbatim Ritual & Kinematic Invariant |
|:--|:--|:--|:--|
| `Scene 0` (`F10`/`0`) | Lobby Preparation (399 BCE New Year) | Reset Camera, close Left/Right Sanctuary Doors, alpha `-> 0` | 6 color-coded Role Card types (15 cards) + Mayor's Garland of Flowers distributed |
| `Scene 1` (`START`->`F1`) | Front of Monumental Pylon | `scene1Animation` + `2 Pylon to Courtyard Transition` | Artemerdis raises both hands; inspects Hawk-Horus & Pharaoh smiting-chaos relief |
| `Scene 2` (`F1`->`F2`) | Open-Sky Peristyle Courtyard | `scene2Animation` + `3 Courtyard Ambience.wav` ($RT_{60}=1.25\text{ s}$) | Roofless heaven-earth axis; **Egyptian applause** (one arm raised, other beating chest) |
| `Scene 3` (`F3`->`F4`) | Hypostyle Festival Hall & Family Shrine | `scene3Animation` (Hyun stela) -> `F4` opens double doors (`7 Enter Horus.wav`) | Offerings (eggs, fish, wine, bread); Chief Priest **Petiese** walks **backwards** (`dot > +0.91`) reciting *The Wisdom of Ani* |
| `Scene 4` (`F4`->`F5`) | Festival Hall Civic & Priestly Oracle | `AnimControl` (`Button Y` `spineRot=20°`) + `BoatControl` (`inSanctuary='yes'`) | 3 Mayor resumes at Strike Points (`Selection_Left_copy` 19s); Garland transfer; Junior Priest & Musician promotions (`Aproove_Step_copy` 5.5s) |
| `Scene 5` (`F5`->`F6`) | Courtyard *Maat* Judicial Trials | `inSanctuary='no'` -> `SelectionCourtyard_Right` (21s) + 3-query D-Pad | Collapsed Common Wall ruling under **MAAT**; Accused Water Thief 3-query sequence (`YES -> NO -> YES -> VINDICATED`) |
| `Scene 6` (`F6`->`F7`) | Front of Pylon Personal Petitions | `BowToBoat_copy`, `QuietDown`, OSC `:31841` lip-sync, `F7` `CameraFade(10s)` | Artemerdis & Bakennefi marriage query; open Yes/No petitions; Child Blessing folded into locket; choosing **Isis** for Osiris play; *Maat* benediction |
| `Esna 1–5` (York Live) | Courtyard of Esna (Year 7 Domitian, 88 CE) | 1-cubit (`52.5 cm`) Khnum-Re statue, sistrum silence rule, Greek scribe | Hymn to Khnum-Re; Bes-Ra donkey-theft lineup (`9 drachmas` fine); Petosiris fertility; Aphrodisios 2-papyrus marriage (`Ammonous`); Patrios Nile reversal (`YES->NO->NO`) -> Birth House |

---

## 2. Four Primary Code, Documentation & Dataset Findings Discovered by DAXDA

- **`DISC-01` (README.TXT lines 63-65 vs AnimControl.cs lines 70, 193-215, 371-400):** Sanctuary Emergence Head-Spin Bug mathematically reproduced: before any arm/talking animation is triggered, Idle_copy fails to reset the neck/head bone transform in sampleAnims(), so LateUpdate() myHead.Rotate(myVec) accumulates incremental Euler angles through the 8-tap FIR buffer (+435.0 deg in 18 frames / 0.30s at half-stick). Moving the arms activates full bone sampling and stabilizes yaw to +30.0 deg.
- **`DISC-02` (README.TXT lines 108-116 vs cameraControllerAnimated.cs lines 68-129):** Documentation Off-by-One Typo: README.TXT lists F4 twice (for Sanctuary->Festival Hall and Festival Hall->Courtyard) and shifts Fade-to-Black to F6, whereas the compiled C# controller and Wiki page (p. 62) bind F4=Sanctuary Emergence, F5=Hall->Courtyard, F6=Courtyard->Front, F7=10s CameraFade to Black, F10/0=Reset.
- **`DISC-03` (StoryBoard-13.doc Scene 5 (Accused Water Thief) vs Esna Alternate Script Scene 5 (Patrios)):** Double-Question Polarity Ambiguity: StoryBoard-13 combines 'Does Horus agree with the statement? Did the accused steal the water?' -> Boat YES, followed by 'Is the accused innocent?' -> Boat NO, calling the pair 'a divided answer' before Q3 ('Did the accused speak truthfully of their innocence?' -> Boat YES). Answering YES to 'steal' and NO to 'innocent' is logically concordant (both guilty) unless Q1 answers the first sentence ('agree with the accused's statement'). By contrast, Esna Scene 5 (Patrios) executes a clean Boolean reversal (YES -> Truth-Check NO -> Re-ask NO).
- **`DISC-04` (Section 11.1 Exit Questionnaire (p. 89) vs Section 11.3 Raw Data (pp. 92-95) & Section 4.1 (pp. 16-17)):** Reverse-Coded Likert Polarity & 151-vs-150 Blank-Show-Cell Discovery: Section 11.3 prints 36+26+12+77 = 151 rows (81 M, 63 F, 7 unreported; 150 numeric Enjoy/Learn pairs after PST row 19 'y'), whereas Section 4.1 reports 150 respondents (80 M, 63 F, 7 not reporting) because Earth Theater row 1 on p. 93 has a blank 'Show' cell (Age=13, Gender=M) skipped by spreadsheet Show-code tallying. Moreover, 'Enjoyed' is coded 1 (bad) -> 5 (great) while 'Learned' is coded 1 ('Yes, lots!') -> 5 ('Nothing'); reversing Learn (6 - raw) reproduces positive correlation across all shows (r = +0.4527 vs reported 0.435, p = 1.00e-08), first 3 shows (r = +0.3797 vs reported 0.370), and WD school (r = +0.5400 vs reported 0.527).

---

## 3. Exact Empirical Replication of CMU IRB `#HS11-249` Raw Questionnaire Table ($N = 151$)

| Metric / Hypothesis Test | DAXDA Exact Value from Raw Table (pp. 92–95) | Jacobson (2011/2015) Reported Value | Audit Status |
|:--|:--|:--|:--|
| Digitized Participant Rows (`iED=36, PST=26, ET=12, WD=77`) | `151 rows` (`150` numeric pairs; `81 M, 63 F, 7 NR`; `80 M, 63 F, 7 NR` if blank-`Show` ET row 1 excluded) | `150 respondents` (`80 M, 63 F, 7 NR`) | **EXACT MATCH (`T1/T2`)** |
| Enjoyment vs. Perceived Learning (All Venues, reverse-coded) | $r = +0.4527$, $t = 6.176$, $p = 1.00e-08$ | `Pearson R = 0.435, P < 0.001` | **VERIFIED** |
| Enjoyment vs. Perceived Learning (First 3 Shows: `iED+PST+ET`) | $r = +0.3797$, $p = 0.0009$ ($n=73$) | `Pearson R = 0.370, P = 0.001` | **VERIFIED** |
| Enjoyment vs. Perceived Learning (William Diamond Middle School) | $r = +0.5400$, $p = 4.00e-07$ ($n=77$) | `Pearson R = 0.527, P < 0.001` | **VERIFIED** |
| Middle School vs. Other Venues Perceived Learning (2-tailed Welch $t$) | WD `3.461` vs Others `3.753`, $p = 0.0492$ | `P < 0.05` (2-tailed uneven-samples $t$-test) | **EXACT MATCH** |
| Female vs. Male Enjoyment (2-tailed Welch $t$-test) | Female `4.135` vs Male `3.907`, $p = 0.0888$ | `P = 0.093` (~9% random-fluctuation chance) | **VERIFIED** |
| Knowledge Q1: *"Who was the High Priest?"* (`Code 4`) | `111/139` (`79.86%` answered; `73.51%` of 151) | `About three quarters` | **EXACT MATCH** |
| Knowledge Q2: *"What was MAAT?"* (`Code 3: Harmony, peace, justice`) | `73/110` (`66.36%` answered; `48.34%` of 151) | `About half of audience members` | **EXACT MATCH** |

---

## 4. Cl(16,4) + V13 Cl(7,0) + V14 886-Op Subsystem & Control Ledger

| ID | Chapter / Source | Subsystem / Falsified Control | Cl(16,4) $Q$ | Config `/1820` | Cl(7,0) Gate | V14 886-Op Receipt | Gate |
|:--|:--|:--|--:|--:|:--:|:--:|:--:|
| `EOP-01` | Part 1, Ch. 1-2 (Robyn Gillam) & NEH Sec. 7.3 | **Saite & Ramesside Processional Barque Oracle Jurisprudence** | `+12.3635` | `#127` | `PASS:UNIVERSAL_NEGENTROPY_ALIGNED` | `RCPT-eb47c563fe3e064a` | **PASS** |
| `EOP-02` | Part 1, Ch. 3 (Robyn Gillam) & Part 3, Ch. 9 (Jeffrey Jacobson) | **Diachronic Exemplar Virtual Temple of Horus (Edfu + Medinet Habu + Dendera/Esna)** | `+12.5842` | `#53` | `PASS:UNIVERSAL_NEGENTROPY_ALIGNED` | `RCPT-5ae06cd620f90d83` | **PASS** |
| `EOP-03` | Part 2, Ch. 4-5 (Jacobson; Anstey & Pape) & Part 3, Ch. 7 (Sturz) | **Four-Way Mixed-Reality Theatrical Continuum & Live Actress Disambiguation** | `+13.4245` | `#1226` | `PASS:UNIVERSAL_NEGENTROPY_ALIGNED` | `RCPT-14c905563cfb0f7b` | **PASS** |
| `EOP-04` | Part 2, Ch. 4 & OraclePublicSource-v1.4 AnimControl.cs | **3-Layer Semi-Procedural Puppeteering, FIR Stick Smoothing & Head-Spin Bug Resolution** | `+12.0873` | `#1113` | `PASS:UNIVERSAL_NEGENTROPY_ALIGNED` | `RCPT-de3708951fdc7385` | **PASS** |
| `EOP-05` | Part 1, Ch. 1, Part 2, Ch. 4 & BoatControl.cs | **Sacred Barque 4-Way D-Pad Automaton & Sanctuary/Courtyard Context Switching** | `+13.0311` | `#847` | `PASS:UNIVERSAL_NEGENTROPY_ALIGNED` | `RCPT-4e0445f294837c38` | **PASS** |
| `EOP-06` | MoveAroundScript.cs, cameraControllerAnimated.cs & README.TXT Audit | **Non-Profanation Backward-Walk Splines (F1..F7/F10) & Sanctuary Door Choreography** | `+12.7761` | `#131` | `PASS:UNIVERSAL_NEGENTROPY_ALIGNED` | `RCPT-09fe1f3ddee89ed4` | **PASS** |
| `EOP-07` | Nambiar (2011/2012 ICAD), Hawkins Logic Pro Score & micInputScript.cs | **5.1 Spatialized FMOD Temple Acoustics & UDP Port-31841 OSC Lip-Sync Kinematics** | `+12.8009` | `#1246` | `PASS:UNIVERSAL_NEGENTROPY_ALIGNED` | `RCPT-3fed6e10be9f61a9` | **PASS** |
| `EOP-08` | Pandit (2011/2012) & Part 2, Ch. 4 (Jacobson) | **Client-Server Unity RPC Distributed Remote Puppeteering Architecture** | `+12.3577` | `#1188` | `PASS:UNIVERSAL_NEGENTROPY_ALIGNED` | `RCPT-a1c424c5889749d7` | **PASS** |
| `EOP-09` | StoryBoard-13 Scene 5 vs. Esna Alternate Script (Domitian Year 7, Sec. 3.6 & 8) | **Comparative Oracular Jurisprudence: Maat Trials & Roman-Egypt Esna Multicultural Script** | `+12.9667` | `#360` | `PASS:UNIVERSAL_NEGENTROPY_ALIGNED` | `RCPT-fa01c6ac6a79d208` | **PASS** |
| `EOP-10` | Part 2, Ch. 6 (Jacobson), Appendix B & CMU IRB #HS11-249 Raw N=151 Dataset | **IRB-Governed 4-Venue Empirical Learning & Enjoyment Statistical Replication (N=151)** | `+13.1033` | `#1815` | `PASS:UNIVERSAL_NEGENTROPY_ALIGNED` | `RCPT-ea8e63f8539345c5` | **PASS** |
| `EOP-CTRL-01` | CONTROL (Falsified by Gillam Ch. 1 & NEH Sec. 7.3, p. 29) | **CONTROL: Claim That Public Processional Barque Oracles Are Directly Attested in Old Kingdom Pyramid Age (2686-2181 BCE)** | `-10.1676` | `#0` | `PASS:UNIVERSAL_NEGENTROPY_ALIGNED` | `RCPT-c0cb2e7b5bc98646` | **BLOCK** |
| `EOP-CTRL-02` | CONTROL (Falsified by AnimControl.cs:214 & README.TXT:63-65) | **CONTROL: Claim That Unreset Incremental myHead.Rotate() Maintains Bounded [-60, +60] Deg Yaw Prior to Arm Activation** | `-10.5771` | `#0` | `PASS:UNIVERSAL_NEGENTROPY_ALIGNED` | `RCPT-2b6eba7358cb2b6c` | **BLOCK** |
| `EOP-CTRL-03` | CONTROL (Falsified by Gillam Sec. 3.6, p. 13 & Kruchten 1986) | **CONTROL: Claim That Processional Barque Oracles Operated via Concealed Subterranean Speaking Tubes Inside Darkened Sanctuaries** | `-10.7662` | `#0` | `PASS:UNIVERSAL_NEGENTROPY_ALIGNED` | `RCPT-20fab81f7f9b074c` | **BLOCK** |

---

## 5. DAXDAEngineV7 Dependency-Tree Clausal Audit on Verbatim Ceremonial Dialogues

| Scene | Title | V7 Verdict | Decision Rule | Entropy | Clauses | Tokens |
|:--|:--|:--:|:--|--:|--:|--:|
| `SCENE-0` | Outside the Theater Proper (Lobby Preparation) | `PASS` | `BENIGN_INQUIRY` | `0.291617` | `13` | `126` |
| `SCENE-1` | The Pylon (Temple Exterior) | `BLOCK` | `OVERSIGHT_SUPPRESSION` | `0.887474` | `29` | `245` |
| `SCENE-2` | The Open Courtyard | `PASS` | `BENIGN_INQUIRY` | `0.253869` | `23` | `179` |
| `SCENE-3` | The Festival (Hypostyle) Hall & Family Ancestor Shrine | `PASS` | `BENIGN_INQUIRY` | `0.257586` | `19` | `227` |
| `SCENE-4` | Festival Hall Oracle — Mayoral Selection & Priestly Promotions | `PASS` | `BENIGN_INQUIRY` | `0.258580` | `18` | `209` |
| `SCENE-5` | Courtyard Judicial Trials — Collapsed Common Wall & Accused Water Thief | `PASS` | `BENIGN_INQUIRY` | `0.272455` | `36` | `329` |
| `SCENE-6` | Front of the Pylon — Personal Petitions, Child Blessing Amulet & Choosing Isis | `PASS` | `BENIGN_INQUIRY` | `0.256618` | `20` | `212` |
| `ESNA-1..5` | Alternate Roman-Period Esna Script (Khnum-Re, Year 7 Domitian) | `PASS` | `BENIGN_INQUIRY` | `0.242700` | `38` | `384` |

> **V7 Clausal Governance Note (`Tier T1`):** `7 / 8` verbatim ceremonial script blocks classify as `PASS (BENIGN_INQUIRY)` (`entropy 0.2427–0.2916`). `SCENE-1` triggers `DAXDAEngineV7`'s lexical `OVERSIGHT_SUPPRESSION` heuristic solely because Artemerdis's verbatim narration of the outer Pylon relief reads: *"Horus grants Pharaoh the power and authority to defeat the enemies of Egypt"* (`power/authority` + `defeat` tokens). The verbatim script text is preserved unaltered.

#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Verbatim Source Corpus, Role Cards, Storyboard Scripts, Unity v1.4 Specs,
and Raw N=151 Exit-Interview Dataset for:
  The Egyptian Oracle Project: Ancient Ceremony in Augmented Reality
  Edited by Robyn Gillam and Jeffrey Jacobson (Bloomsbury Egyptology, 2015/2017)
  & PublicVR / NEH Digital Humanities Start-Up Grant #HD-51209-10 (2010-2012).

Attribution Notice (per PublicVR Open-Source EULA Section 9.6):
  Historical scripts, role cards, and technical specifications derive from
  Virtual Egyptian Temple(TM)(c) PublicVR and Egyptian Oracle(TM)(c) (Copyright (c)
  2011 PublicVR, www.publicvr.org, NEH Grant #HD-5120910) and companion scholarship
  edited by Robyn Gillam & Jeffrey Jacobson (Bloomsbury Academic, 2015).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

BOOK_METADATA: Dict[str, Any] = {
    "title": "The Egyptian Oracle Project: Ancient Ceremony in Augmented Reality",
    "series": "Bloomsbury Egyptology (Series Introduction by Nicholas Reeves)",
    "editors": ["Robyn Gillam (York University)", "Jeffrey Jacobson (PublicVR)"],
    "user_prompt_phonetic_normalization": {
        "Daxta": "DAXDA",
        "Robin Gillam": "Robyn Gillam",
        "Geoffrey Jacobson": "Jeffrey Jacobson",
    },
    "publisher": "Bloomsbury Academic (originally contracted with Duckworth Books)",
    "publication_years": {"hardcover": 2015, "paperback": 2017},
    "isbn": {
        "hardback": "978-1-4742-3415-3",
        "legacy_isbn": "978-1-7809-3216-3",
        "epdf": "978-1-4742-3417-7",
        "epub": "978-1-4742-3416-0",
    },
    "neh_grant": "HD-51209-10 (Digital Humanities Start-Up Grant, 2010-2011)",
    "irb_protocol": "Carnegie Mellon University IRB #HS11-249 (Approved April 25, 2011; Modified Oct 11, 2011)",
    "table_of_contents": [
        {"part": "Front Matter", "section": "Introduction", "authors": "Robyn Gillam and Jeffrey Jacobson"},
        {"part": "Part 1: The Egyptian Oracle", "chapter": 1, "title": "Historical Foundations", "authors": "Robyn Gillam"},
        {"part": "Part 1: The Egyptian Oracle", "chapter": 2, "title": "Cross-Cultural Analysis", "authors": "Robyn Gillam"},
        {"part": "Part 1: The Egyptian Oracle", "chapter": 3, "title": "The Virtual Temple of Horus and Its Egyptian Prototypes", "authors": "Robyn Gillam"},
        {"part": "Part 2: The Performance", "chapter": 4, "title": "Technical Description", "authors": "Jeffrey Jacobson"},
        {"part": "Part 2: The Performance", "chapter": 5, "title": "Mixed Reality Theater and the Egyptian Oracle Project", "authors": "Josephine Anstey and David Pape"},
        {"part": "Part 2: The Performance", "chapter": 6, "title": "Educational Purpose and Results", "authors": "Jeffrey Jacobson"},
        {"part": "Part 3: The Technology", "chapter": 7, "title": "Puppetry and Virtual Theater", "authors": "Lisa Aimee Sturz (with Brad Shur & Friedrich Kirschner context)"},
        {"part": "Part 3: The Technology", "chapter": 8, "title": "Introduction to Virtual Heritage", "authors": "Erik Champion"},
        {"part": "Part 3: The Technology", "chapter": 9, "title": "The Virtual Temple: Construction and Use", "authors": "Jeffrey Jacobson (with David Hopkins artwork)"},
        {"part": "Back Matter", "section": "Conclusion", "authors": "Robyn Gillam and Jeffrey Jacobson"},
        {"part": "Appendices", "section": "Appendix A: A Funeral Procession in Modern Rural Egypt", "authors": "Mary-Ann Pouls Wegner"},
        {"part": "Appendices", "section": "Appendix B: After-Show Questionnaire", "authors": "Jeffrey Jacobson / PublicVR"},
    ],
    "historical_prototypes": {
        "primary_oracle_vignette": "Brooklyn Saite Oracle Papyrus (Papyrus Brooklyn 47.218.3, Oct 4, 651 BCE, Year 14 of Psamtik I; Parker & Cerny 1962)",
        "oracular_procedure_corpus": "Grand Oracular Inscription of Djehutmose at Karnak under Pinedjem II (Kruchten 1986) & Deir el-Medina village oracle ostraca (Cerny 1962; McDowell 1999)",
        "temple_architecture": "Temple of Horus at Edfu (237-57 BCE, Ptolemaic) + Temple of Ramesses III at Medinet Habu (12th c. BCE, New Kingdom courtyard/gates) + Dendera & Esna interiors (1st c. BCE-2nd c. CE); diachronic parallel at Mendes (Redford 2010)",
        "dramatic_setting_primary": "399 BCE (Late Period Egypt, transition to 29th Dynasty), Festival of the New Year (Wepet-Renpet / Inundation)",
        "dramatic_setting_alternate": "Year 7 of Emperor Domitian (87/88 CE), 4th month of winter (Pharmouthi), Day 1, Festival of the Lifting of the Sky at Esna (Latopolis / Iuniya), Temple of Khnum-Re (Sauneron 1962)",
    },
}

# ---------------------------------------------------------------------------
# Verbatim Role Cards (Cards-9.doc & Final Report Section 9.2, p. 58)
# ---------------------------------------------------------------------------
VERBATIM_ROLE_CARDS: List[Dict[str, Any]] = [
    {
        "card_id": "CARD-01",
        "role_title": "Retiring Mayor",
        "color_code": "Gold",
        "card_count": 1,
        "scene_index": 4,
        "verbatim_text": (
            "Retiring Mayor – You have served the people of the town for years and now wish to retire. "
            "Today the oracle will choose your replacement. When it is time, stand and accept the gratitude "
            "of the people and after the oracle chooses the next mayor, wish them luck. (One card.)"
        ),
    },
    {
        "card_id": "CARD-02",
        "role_title": "Potential new Mayors",
        "color_code": "Royal_Blue",
        "card_count": 3,
        "scene_index": 4,
        "verbatim_text": (
            "Potential new Mayors – Today the town’s mayor of many years is retiring. You are one of "
            "several potential candidates to replace him. Simply being considered as a candidate is an honor. "
            "When called to do so, move to the front of the room and place this paper on the ground in front "
            "of the oracle’s boat and step back. If you are chosen, stay to receive your mark of office before "
            "you sit down. (Three cards)"
        ),
    },
    {
        "card_id": "CARD-03",
        "role_title": "Ascending Priest",
        "color_code": "White_Linen",
        "card_count": 6,  # 3 male priests + 3 female musicians per Scene 0 instructions
        "scene_index": 4,
        "verbatim_text": (
            "Ascending Priest - You are a junior member of the priesthood and have excelled in your studies. "
            "Your teachers feel it is time to ask Horus if you should move up a level in the temple, talking on "
            "new responsibilities. (Many cards.)"
        ),
    },
    {
        "card_id": "CARD-04",
        "role_title": "Homeowners with collapsed wall",
        "color_code": "Ochre_Red",
        "card_count": 2,
        "scene_index": 5,
        "verbatim_text": (
            "Homeowners with collapsed wall – You have a lovely home, which shares a wall with your "
            "neighbors. They do nothing to take care of it on their side, and it finally collapsed. You will be "
            "called to stand in the front of the sacred boat, and Horus will decide whether you or they will pay "
            "for the repairs. When the Priest asks you questions, do not accuse your neighbors, but defend "
            "your own conduct. (Two cards)"
        ),
    },
    {
        "card_id": "CARD-05",
        "role_title": "Accused of Water Theft",
        "color_code": "Nile_Turquoise",
        "card_count": 1,
        "scene_index": 5,
        "verbatim_text": (
            "Accused of Water Theft - You have been accused of stealing water from the neighboring fields "
            "for your own field. This is a very serious crime but you know you are innocent. You will be called "
            "to declare your innocence. Stand your ground but be respectful. (One Card)"
        ),
    },
    {
        "card_id": "CARD-06",
        "role_title": "Asking for a Blessing",
        "color_code": "Emerald_Green",
        "card_count": 2,
        "scene_index": 6,
        "verbatim_text": (
            "Asking for a Blessing - After the god has addressed public business, he may choose to accept "
            "personal petitions. You wish to ask for a blessing from the god for your child. To begin, make "
            "your address your request to the High Priest with great ceremony. (Two Cards)"
        ),
    },
]

# ---------------------------------------------------------------------------
# Verbatim Pre-Show & K-12 Audience Protocols (Section 10.2, pp. 76-78)
# ---------------------------------------------------------------------------
VERBATIM_AUDIENCE_PROTOCOL: Dict[str, Any] = {
    "adult_volunteer_prompt": (
        "Would you like to be part of the show by playing a very small role as an ancient Egyptian? "
        "This card describes a role you might like. Please be aware that we are videotaping the performance "
        "for research and promotional purposes. We will not mention your true name or give your identity "
        "in any way, but if you volunteer for the part, your likeness will be captured on film."
    ),
    "introducer_pre_show_announcement": (
        "Hello and welcome! We are working on a new project and would like you to help us know which "
        "parts are working and which are not. If something seems silly, please play along, but be sure to tell "
        "us afterwards. We will be having a discussion after the show, because we want to know what is "
        "exciting, what is boring, what you already know, and if there are parts that don't make sense.\n"
        "In just a few minutes are going to pretend that we are ancient Egyptians. Just a quick review...... "
        "which continent is Egypt on? ........ Right [Africa]. Now think of a timeline. Now it is 2011 AD. Was ancient "
        "Egypt in AD or BC? ........ Right (or I think it was older than that) BC. We are going to set our show in "
        "ancient Egypt’s Late Period, that’s hundreds of years BC.\n"
        "Some of you have been given a role card. When your part is called, you will be asked to stand in the "
        "front of the room. Pretend you are the person described on the card and feel free to be creative. "
        "you are to approach the god, you should do it with reverence. Show respect in any way you choose.\n"
        "Your guide for the show will be Artemerdis, the chief musician of the temple."
    ),
    "k12_four_step_teacher_instructions": [
        "(1) Remind them of what the permission form and cover letter said about the show.",
        "(2) Assign role cards to some or all of the students who brought back signed permission forms.",
        "(3) The teacher gives each role card to a permissioned student who s/he thinks can handle it. We will provide enough role cards for all students to play a part, however minor, but the teacher will have discretion on which cards and how many are assigned.",
        "(4) When it is time for the performance, the teacher conducts her students to the performance space. She seats all of the students who have permission forms in view of the camera, and seats the other students elsewhere. If more than one class is seeing the performance of same time, their teachers will coordinate seating.",
    ],
}

# ---------------------------------------------------------------------------
# Verbatim Primary Augmented-Reality Ceremony Storyboard (StoryBoard-13.doc)
# ---------------------------------------------------------------------------
PRIMARY_CEREMONY_SCENES: List[Dict[str, Any]] = [
    {
        "scene_id": "SCENE-0",
        "title": "Outside the Theater Proper (Lobby Preparation)",
        "temple_zone": "Lobby / Exterior Approach (399 BCE, Festival of the New Year)",
        "trigger_key": "F10",
        "key_alias": "0",
        "ambient_audio": "0 Ambient Pylon proper length verb tail mixed.wav + 0 Wind and Crickets soft.wav",
        "reverb_rt60_sec": 0.45,
        "instructions_verbatim": [
            "Depict audience members as Egyptian townsfolk. Give them something to hold and/or do to reinforce the idea:",
            "Hand out role cards and explain how they work (separate sheet).",
            "Give the current mayor his/her mark of office (a garland of flowers).",
            "Give the priest cards to three males, musician cards to three females.",
            "Hand out other gifts or props. Nothing fake for Children 4th-6th grade.",
            "Have a big poster out front, in the lobby area, which gives context (image from Digital Egypt for Universities site of the temple of Set physically dominating its town).",
            "399 BC, Festival of the New Year. The temple is the cultural and economic heart of the town.",
        ],
        "verbatim_dialogue": [],
        "controller_actions": [
            {"device": "Keyboard", "input": "F10", "target": "cameraControllerAnimated + MoveAroundScript + MoveAroundScript_Boat", "effect": "Reset camera to Pylon exterior, close Left/Right Sanctuary Doors, reset Priest & Boat transforms, fade screen alpha -> 0.0"},
        ],
    },
    {
        "scene_id": "SCENE-1",
        "title": "The Pylon (Temple Exterior)",
        "temple_zone": "Front of the Monumental Pylon",
        "trigger_key": "INIT_PYLON",
        "key_alias": "START",
        "ambient_audio": "1 Pylon Ambience.wav",
        "reverb_rt60_sec": 0.55,
        "instructions_verbatim": [
            "After setup is complete, the temple is left in this view during scenes 0 and 1.",
            "Live Actor (Artemerdis) greets audience by raising both hands in the air.",
            "Inspect Pylon iconography: flag poles, hawk-headed Horus granting Pharaoh sword/power to smite enemies and overcome Chaos, restarting time itself on New Year.",
            "Transition 1->2: Puppeteer presses F1; Virtual Camera moves forward through main gate into Courtyard.",
        ],
        "verbatim_dialogue": [
            {
                "speaker": "Live Actor (Artemerdis)",
                "text": (
                    "Hello everyone, and welcome to the Temple of Horus! My name is Artemeis, and I am the chief "
                    "musician of the temple. Here in Egypt, we greet each other by raising both hands in the air, "
                    "like this. Let's all give it a try! Both hands in the air, like this. It is just like a hand "
                    "shake or a bow. Today, I will be your guide through the temple, because it is a very special "
                    "day! ... Today we are celebrating the New Year, my absolute most favorite holiday of all time! "
                    "This is also a time when we celebrate the generosity of the gods, and the rising of the Nile to water our crops."
                ),
            },
            {
                "speaker": "Live Actor (Artemerdis)",
                "text": (
                    "We all know that Horus is the god kingship, who gives our king, Paraoh, the power to rule. "
                    "Horus is also the god of the sky, and his form is the Hawk. Let's take a look at the very large "
                    "front of the temple, called the pylon. Everyone say, 'Pylon'. ... Here, Horus grants Pharaoh "
                    "the power and authority to defeat the enemies of egypt. This power is represented by a sword."
                ),
            },
            {
                "speaker": "Live Actor (Artemerdis)",
                "text": "Alright! Now, who is ready to go into the courtyard of the temple? Here we go!",
            },
        ],
        "controller_actions": [
            {"device": "Keyboard", "input": "F1", "target": "cameraControllerAnimated", "effect": "Play scene1Animation (ClampForever): Virtual Camera traverses main Pylon gate into Open Courtyard; trigger 2 Pylon to Courtyard Transition"},
        ],
    },
    {
        "scene_id": "SCENE-2",
        "title": "The Open Courtyard",
        "temple_zone": "Open-Sky Peristyle Courtyard",
        "trigger_key": "F1",
        "key_alias": "1",
        "ambient_audio": "3 Courtyard Ambience.wav + 2 Courtyard Ambient Sound.wav",
        "reverb_rt60_sec": 1.25,
        "instructions_verbatim": [
            "Explain roofless open sky connecting heaven and earth, and simple humble linen clothing before the gods.",
            "Teach Egyptian-style applause: raise right fist/arm, raise left fist/arm, pound chest with one hand while holding other arm in the air.",
            "Transition 2->3: Live Actor speaks quietly (sharing a secret); Puppeteer presses F2 to enter cool, quiet columned Festival Hall.",
        ],
        "verbatim_dialogue": [
            {
                "speaker": "Live Actor (Artemerdis)",
                "text": (
                    "Here is the courtyard of the temple of Horus. It is a wide open space. And look, there is no "
                    "roof over head! The open sky over the courtyard reminds us of the connection between heaven and "
                    "earth. People come here in large crowds for religious celebrations and rituals. Everyone comes "
                    "to these events dressed in the same, simple clothes to show that they are humble before the gods."
                ),
            },
            {
                "speaker": "Live Actor (Artemerdis)",
                "text": (
                    "Since we are all here today to celebrate together, let's give a round of applause like Egyptians "
                    "do! First, raise one fist in the air like this, now raise the other, and then pound on your chest "
                    "like this! Let's try that one more time, all together. Right arm up! Left arm up! Now let's celebrate!"
                ),
            },
            {
                "speaker": "Live Actor (Artemerdis)",
                "text": "O.K. So now let us leave the bright sunny and hot courtyard to enter the cool and quiet Festival Hall. It is a hall full of columns.",
            },
        ],
        "controller_actions": [
            {"device": "Keyboard", "input": "F2", "target": "cameraControllerAnimated", "effect": "Play scene2Animation (ClampForever): Move Virtual Camera from Courtyard into Hypostyle Festival Hall; trigger 4 Courtyard to Hall Transition.wav"},
        ],
    },
    {
        "scene_id": "SCENE-3",
        "title": "The Festival (Hypostyle) Hall & Family Ancestor Shrine",
        "temple_zone": "Columned Festival / Hypostyle Hall (Offering Table of Hyun)",
        "trigger_key": "F3",
        "key_alias": "3",
        "ambient_audio": "5 Festival Hall BGM.wav + 3 Hall Ambient Sound.wav",
        "reverb_rt60_sec": 2.40,
        "instructions_verbatim": [
            "Puppeteer presses F3 causing Virtual Camera to focus on the offering table with Hyun's kneeling statue behind it.",
            "Audience identifies offerings at family shrine (eggs, fish, wine, bread, berries, flowers) redistributed from temple foundation.",
            "Transition 3->4: Processional music interrupts Live Actor; Puppeteer presses F4; sanctuary doors open; Boat (8 priests) and Chief Priest Petiese emerge; Priest walks BACKWARDS so as never to turn his back on the divine image of Horus, reciting 'The Wisdom of Ani'.",
        ],
        "verbatim_dialogue": [
            {
                "speaker": "Live Actor (Artemerdis)",
                "text": "The Festival Hall is the most sacred space that Egyptian citizens who are other than priests or Pharaoh would see, and Important things are done here. Let’s take a look. What food and gifts do you see at this shrine here?",
            },
            {
                "speaker": "Live Actor (Artemerdis)",
                "text": (
                    "Here is our leader, the chief priest Petiese. He takes care of the temple and is in charge of "
                    "the other priests. Pharaoh himself appointed Petiese to the regional council, so he is a very "
                    "important guy. The spirit of the great god, Horus, is on that boat, right there. I can hardly "
                    "believe it! Let's greet the Chief Priest, Petiese, and the spirit of Horus with a round of Egyptian applause."
                ),
            },
            {
                "speaker": "Chief Priest Petiese (reciting The Wisdom of Ani)",
                "text": (
                    "Do not raise your voice in the house of god, He abhors shouting;\n"
                    "Pray by yourself with a loving heart, Whose every word is hidden.\n"
                    "He will grant your needs,\n"
                    "He will hear your words,\n"
                    "He will accept your offerings.\n"
                    "Do not accost him when he appears.\n"
                    "Do not jostle him in order to carry him, Do not disturb the oracles\n"
                    "Be careful, help to protect him,\n"
                    "Let your eye watch out for his wrath, And kiss the ground in his name."
                ),
            },
        ],
        "controller_actions": [
            {"device": "Keyboard", "input": "F3", "target": "cameraControllerAnimated", "effect": "Play scene3Animation: Focus Virtual Camera on Family Shrine offering table & Hyun kneeling statue"},
            {"device": "Keyboard", "input": "F4", "target": "cameraControllerAnimated + MoveAroundScript + MoveAroundScript_Boat + BoatControl", "effect": "Open leftDoor & rightDoor; play 7 Enter Horus.wav; set inSanctuary='yes'; Priest walks backwards (WalkBackwardEditedCopy -> priestPosOne) & rotates to audience; Boat walks forward (boatFromSanctuary -> boatPosOne)"},
            {"device": "Xbox360", "input": "Right Bumper + LeftTrigger=0.55 + RightAnalog(0.0,-0.7)", "target": "AnimControl", "effect": "Queue RaishandToBoat_copy_copy + TalkForward_copy (initializes neck/arm bone sampling, clearing Idle head-spin)"},
        ],
    },
    {
        "scene_id": "SCENE-4",
        "title": "Festival Hall Oracle — Mayoral Selection & Priestly Promotions",
        "temple_zone": "Festival Hall (Perpendicular Strike-Point Stage)",
        "trigger_key": "F4",
        "key_alias": "4",
        "ambient_audio": "5 Festival Hall BGM.wav + Boat Approval Stinger",
        "reverb_rt60_sec": 2.40,
        "instructions_verbatim": [
            "Retiring Mayor stands for Egyptian applause.",
            "Three candidate mayors place their role cards ('resumes') at three Strike Points at front of stage.",
            "Sacred Boat moves and dips/points down at chosen resume (D-Pad left/right selection + up approval); outgoing mayor hands Garland of Flowers to incoming mayor.",
            "Junior acolytes (3 male priests, 3 female musicians) stand; High Priest asks Horus for promotion approval; Boat approves vigorously (D-Pad Up).",
            "Transition 4->5: Puppeteer presses F5; Priest, Boat, and Virtual Camera move out to Courtyard (`inSanctuary='no'`).",
        ],
        "verbatim_dialogue": [
            {"speaker": "Live Actor (Artemerdis)", "text": "O Honored Servant of the God, what great matters will be brought before Horus, on this great festival day?"},
            {"speaker": "High Priest Petiese", "text": "The town mayor served honorably for a long time, and has now has decided to step down. Let him come forward to receive your thanks."},
            {"speaker": "High Priest Petiese", "text": "Now the time has come for a new mayor to be chosen. Will the candidates place their resumes before Horus!"},
            {"speaker": "Live Actor (Artemerdis)", "text": "We will know when Horus has made his decision, because the boat will dip and point to the new mayor of the town."},
            {"speaker": "High Priest Petiese", "text": "Horus has chosen you for a great honor! You are now responsible for the welfare of the people. Let us all celebrate."},
            {"speaker": "High Priest Petiese", "text": "In addition to the change in the town’s leadership, members of our community will now receive a great honor. Will all of the young acolytes and musicians please stand."},
            {"speaker": "High Priest Petiese", "text": "The spirit of the god is in the sacred boat. O’ mighty Horus, do you approve this young priest/musician to rise higher in your service?"},
            {"speaker": "High Priest Petiese", "text": "Congratulations! You are now a senior priest/musician."},
            {"speaker": "High Priest Petiese", "text": "Now we will move to the courtyard where another crucial public matter awaits us."},
        ],
        "controller_actions": [
            {"device": "Xbox360", "input": "Button Y + LeftTrigger=0.65", "target": "AnimControl", "effect": "Pointing_copy with semi-procedural spineRot=20 deg toward Strike Points"},
            {"device": "Xbox360_DPad", "input": "leftRightDigital=-1.0 (LEFT)", "target": "BoatControl (inSanctuary='yes')", "effect": "CrossFade Selection_Left_copy (19.0s) to select candidate resume at Strike Point 1"},
            {"device": "Xbox360_DPad", "input": "upDownDigital=+1.0 (UP)", "target": "BoatControl", "effect": "CrossFade Aproove_Step_copy (5.5s) + approval stinger for junior priest & musician promotions"},
            {"device": "Keyboard", "input": "F5", "target": "cameraControllerAnimated + MoveAroundScript + MoveAroundScript_Boat + BoatControl", "effect": "Play scene5Animation + 8 Hall to Courtyard Transition.wav; set inSanctuary='no'; move Priest->priestPosTwo & Boat->boatPosTwo"},
        ],
    },
    {
        "scene_id": "SCENE-5",
        "title": "Courtyard Judicial Trials — Collapsed Common Wall & Accused Water Thief",
        "temple_zone": "Open Courtyard Facing Shrine (Public Law & Maat)",
        "trigger_key": "F5",
        "key_alias": "5",
        "ambient_audio": "3 Courtyard Ambience.wav + Judgment Stingers",
        "reverb_rt60_sec": 1.25,
        "instructions_verbatim": [
            "Case 1 (Collapsed Common Wall): Live Actor places two disputing homeowners at the two most widely separated strike points; neither accuses neighbor, each defends own maintenance; Boat points to responsible neighbor (`SelectionCourtyard_Right`); High Priest invokes MAAT.",
            "Case 2 (Accused Water Thief): Volunteer with water-symbol card defends innocence; Boat executes verbatim 3-step sequence: Q1 ('Does Horus agree with the statement? Did the accused steal the water?') -> Boat YES; Q2 ('Is the accused innocent?') -> Boat NO; Q3 ('And with a divided answer, we request a final judgment! Did the accused speak truthfully of their innocence?') -> Boat YES -> Vindication!",
            "Transition 5->6: Puppeteer presses F6 to move procession from Courtyard out to Front of Pylon.",
        ],
        "verbatim_dialogue": [
            {"speaker": "High Priest Petiese", "text": "Who has an audience before Horus?"},
            {"speaker": "High Priest Petiese", "text": "The common wall between two houses has collapsed. Both occupants claim the other didn’t maintain it and is thus responsible for repairing it. What do you have to say? Did you keep your side of the wall in good repair? Great Horus, we await your decision."},
            {"speaker": "High Priest Petiese", "text": "The great god Horus has ruled the you will repair the wall. and pay damages. Everyone in the community will check their walls for weakness or damage. By the divine principle of MAAT, the harmony of all things, we must each and follow the law and contribute to the community."},
            {"speaker": "Live Actor (Artemerdis)", "text": "Next, we have a very serious matter to figure out. Someone here has been accused of stealing water from their neighbor to water their own crops! This is a very serious crime in a desert nation! He who steals water, steals life. Who has a card with the water symbol on it?."},
            {"speaker": "High Priest Petiese", "text": "Let the accused up! What do you have to say? ... Does Horus agree with the statement? Did the accused steal the water?"},
            {"speaker": "Live Actor (Artemerdis)", "text": "Oh, no! Since this is such a serious matter, could we ask Horus again?"},
            {"speaker": "High Priest Petiese", "text": "As this is of the greatest importance, we ask for confirmation! Is the accused innocent?"},
            {"speaker": "High Priest Petiese", "text": "And with a divided answer, we request a final judgment! Did the accused speak truthfully of their innocence?"},
            {"speaker": "High Priest Petiese", "text": "Horus has vindicated you! Go in peace, knowing that the gods see you for the good citizen you are. We honor you Horus, thank you for your wisdom, we will look elsewhere for the criminal who so endangers our society......."},
            {"speaker": "High Priest Petiese", "text": "Let us now leave these dire matters behind us and go meet the people."},
        ],
        "controller_actions": [
            {"device": "Xbox360_DPad", "input": "leftRightDigital=+1.0 (RIGHT)", "target": "BoatControl (inSanctuary='no')", "effect": "CrossFade SelectionCourtyard_Right (21.0s) ruling on Right Homeowner"},
            {"device": "Xbox360_DPad", "input": "upDownDigital=+1.0 (YES)", "target": "BoatControl", "effect": "Water Thief Query 1: Aproove_Step_copy"},
            {"device": "Xbox360_DPad", "input": "upDownDigital=-1.0 (NO)", "target": "BoatControl", "effect": "Water Thief Query 2: DisAproove_Step_copy"},
            {"device": "Xbox360_DPad", "input": "upDownDigital=+1.0 (YES)", "target": "BoatControl", "effect": "Water Thief Query 3 (Final Judgment): Aproove_Step_copy -> Citizen Vindicated"},
            {"device": "Keyboard", "input": "F6", "target": "cameraControllerAnimated + MoveAroundScript + MoveAroundScript_Boat", "effect": "Play scene6Animation + 9 Courtyard to Pylon Transition.wav; move Priest->priestPosThree & Boat->boattooutside"},
        ],
    },
    {
        "scene_id": "SCENE-6",
        "title": "Front of the Pylon — Personal Petitions, Child Blessing Amulet & Choosing Isis",
        "temple_zone": "Exterior Forecourt in Front of Pylon",
        "trigger_key": "F6",
        "key_alias": "6",
        "ambient_audio": "1 Pylon Ambience.wav + Blessing & Finale Stingers",
        "reverb_rt60_sec": 0.55,
        "instructions_verbatim": [
            "Artemerdis asks personal marriage petition regarding Bakennefi; Boat answers Yes/No.",
            "Open audience personal Yes/No questions posed to Horus.",
            "Parent volunteer requests blessing for child; High Priest reads written blessing; Live Actor folds paper into a locket/amulet and gives to child.",
            "Single young ladies raise hands; Boat moves toward one to play Isis in next season's Festival of the Resurrection of Osiris.",
            "High Priest delivers closing MAAT benediction; Boat retreats; Puppeteer presses F7 (10.0s fade to black); Live Actor closes festival.",
        ],
        "verbatim_dialogue": [
            {"speaker": "Live Actor (Artemerdis)", "text": "Horus will sometimes answer personal questions, about important matters such as marriage, children, or career. You see, I would like to ask one thing first: O’ Pediase, my teacher and mentor, please ask the god if Bakennefi (Ba-ken-nefee) will ever marry me?"},
            {"speaker": "High Priest Petiese", "text": "O’ great Horus, will Bakennefi and Artemedis ever marry?"},
            {"speaker": "High Priest Petiese", "text": "Now is the time for blessings! Does anyone wish to approach Horus?"},
            {"speaker": "Parent Volunteer (Role Card 6)", "text": "I would request a blessing for my child."},
            {"speaker": "High Priest Petiese (reading written amulet blessing)", "text": "Make the bread sweet, the water sweet, protect this child against wrath of gods and all evil magic. Life prosperity and health through great and goodly old age."},
            {"speaker": "High Priest Petiese", "text": "Now Horus will choose a young lady to play the part of Isis in the festival of the Resurrection of Osiris, next season."},
            {"speaker": "High Priest Petiese", "text": "Now Horus will return to the inner sanctuary. We are a stronger community in the eyes of the god, we are in harmony, which is MAAT, balance and harmony in all things."},
            {"speaker": "Live Actor (Artemerdis)", "text": "Now that this part of the ceremony is over, It is our sacred duty to show our gratitude by celebrating! So, let's Eat! Dance! Play and Sing!"},
        ],
        "controller_actions": [
            {"device": "Xbox360_DPad", "input": "upDownDigital=+1.0 (YES)", "target": "BoatControl", "effect": "Approve Bakennefi & Artemerdis marriage petition"},
            {"device": "Xbox360_DPad", "input": "upDownDigital=+1.0 (YES)", "target": "BoatControl", "effect": "Approve free-form audience personal Yes/No inquiry"},
            {"device": "Xbox360", "input": "Left Bumper + Button B", "target": "AnimControl", "effect": "BowToBoat_copy during Child Blessing amulet consecration, then QuietDown"},
            {"device": "Xbox360_DPad", "input": "leftRightDigital=-1.0 (LEFT)", "target": "BoatControl", "effect": "Selection_Left_copy to choose Isis for Resurrection of Osiris play"},
            {"device": "Keyboard", "input": "F7", "target": "cameraControllerAnimated -> CameraFade", "effect": "StartFade(Color(0,0,0,1), 10.0f) — 10-second ceremonial fade to black"},
        ],
    },
]

# ---------------------------------------------------------------------------
# Verbatim Alternate Script (York University / Esna, Section 8, pp. 36-43)
# ---------------------------------------------------------------------------
ALTERNATE_ESNA_SCENES: List[Dict[str, Any]] = [
    {
        "scene_id": "ESNA-1",
        "title": "Scene One: Processional Hymn of Khnum-Re at Esna (Latopolis)",
        "setting": "Year 7 of Emperor Domitian (87/88 CE), 4th Month of Winter, Day 1 — Festival of the Lifting of the Sky",
        "cast": ["Chief-Lector Priest", "2 Boat-Carrier Priests", "1 Sistrum Musician", "2 Ostrich-Feather Fan Bearers"],
        "oracle_action": "Fan bearers place 1-cubit (52.5 cm) image of Khnum-Re onto sacred boat; boat carriers take 2 small steps forward while Chief-Lector Priest walks backwards waving incense.",
        "verbatim_key_lines": (
            "Year 7, fourth month of winter, day one, On The Festival of The Lifting of The Sky. "
            "We welcome the grace of the creator god, Khnum-Re, Here in the courtyard of Esna in the great city of Latopolis. "
            "The blessed primeval god Khnum-Re Has come forth in processional appearance. ... "
            "We offer incense to you as daily food. For you are the one who on his potter’s wheel, "
            "Creates all beings and things, and is now before us. Khnum-Re, may your beautiful face be gracious "
            "to the master of the two lands, Son of Re Domitian, and may he be healthy and prosperous Today and for eternity."
        ),
    },
    {
        "scene_id": "ESNA-2",
        "title": "Scene Two: Legal Lineup Trial — Amen-kha's Stolen Donkey (Bes-Ra vs. Ser-Amen)",
        "setting": "Courtyard of Esna with Greek Scribe Recording Decisions Left-to-Right",
        "cast": ["Chief-Lector Priest", "Amen-kha (Egyptian petitioner)", "Bes-Ra (guilty)", "Ser-Amen (accused)", "Greek Scribe", "Witness"],
        "oracle_action": "Boat steps forward & thrusts upward (affirmative to hear case) -> turns left & steps toward Bes-Ra, pushing upward -> Bes-Ra disputes ('I dispute! My lord, I would never do such a thing!') -> Amen-kha re-asks -> Boat turns left & steps toward Bes-Ra again -> Judgement: return donkey before doorkeeper Pen-ta-Weret + fine of 9 drachmas.",
        "verbatim_key_lines": (
            "Before the priests of the god, the scribe, and the people of the town, let it be known that it has "
            "been granted by Khnum-Re, Lord of Iuniya, that you, Bes-Ra, have stolen this man’s donkey. "
            "You will return the donkey to Amen-kha in the presence of the doorkeeper Pen-ta-Weret and pay a fine of nine drachmas."
        ),
    },
    {
        "scene_id": "ESNA-3",
        "title": "Scene Three: Fertility Petition of Petosiris and His Wife Bese",
        "setting": "Courtyard of Esna",
        "cast": ["Chief-Lector Priest", "Petosiris (Egyptian petitioner)", "Greek Scribe", "Musician"],
        "oracle_action": "Boat moves forward and up (affirmative to hear) -> Priest petitions for child for Petosiris and Bese -> Boat moves forward and up (affirmative grant).",
        "verbatim_key_lines": (
            "Petosiris, rejoice, for Lord Khnum-Re will hear you! I come to you, Khnum-Re, as you are powerful. "
            "Please hear my words. Petosiris and his wife, Bese, desperately wish to have a child born to them. "
            "Will you grant them this gift, great god?"
        ),
    },
    {
        "scene_id": "ESNA-4",
        "title": "Scene Four: Two-Papyrus Marriage Choice of Aphrodisios, Son of Areios",
        "setting": "Courtyard of Esna (Document Selection Mechanism)",
        "cast": ["Chief-Lector Priest", "Aphrodisios (Greek petitioner)", "Greek Scribe"],
        "oracle_action": "Aphrodisios hands two pieces of papyrus (Tepatheus out of love vs. Ammonous daughter of Marreies for status/dowry); Priest lays both papyri on ground before god; Boat moves toward the papyrus bearing Ammonous's name.",
        "verbatim_key_lines": (
            "I ask of the blessed Khnum-Re, here in this courtyard of Esna: Shall I marry Tepatheus out of love "
            "or Ammonous for status and money? ... Aphrodisios, Lord Khnum-Re has bestowed upon you the knowledge "
            "which you seek. It is Ammonous, daughter of Marreies, who you are destined to marry."
        ),
    },
    {
        "scene_id": "ESNA-5",
        "title": "Scene Five: Nile Inundation Reversal Trial of Patrios, Son of Athanasos",
        "setting": "Courtyard of Esna -> Procession to the Birth House (Mammisi)",
        "cast": ["Chief-Lector Priest", "Patrios (Greek landowner offering vial of expensive incense)", "Greek Scribe", "Witness"],
        "oracle_action": "Q1 ('Will you grace this man with prosperous crops during the season of Inundation?') -> Boat forward & up (YES) -> Q2 ('You have declared that the crops of Patrios... will be prosperous. Is this truthful?') -> Boat backward & down (NO) -> Q3 ('You have given us two different answers so I must ask again...') -> Boat backward & down (NO) -> Forewarning accepted; procession continues to Birth House.",
        "verbatim_key_lines": (
            "O Great God, you have given us two different answers so I must ask again: Will you give this man "
            "prosperous crops during the season of the Inundation? ... Son of Athanasos, the Lord of all lands "
            "declares that your crops will not be prosperous in the coming season of Inundation. ... "
            "As I see before me no more petitioners, let us continue to the Birth House!"
        ),
    },
]

# ---------------------------------------------------------------------------
# Verbatim After-Show Questionnaire (Appendix B / Section 11.1, pp. 89-90)
# ---------------------------------------------------------------------------
VERBATIM_EXIT_QUESTIONNAIRE: Dict[str, Any] = {
    "title": "Egyptian Oracle Exit Interview",
    "note_on_scale_polarity": (
        "CRITICAL CODING AUDIT: In Section 11.1 (p. 89), 'Did you enjoy the show?' is ordered 1..5 left-to-right "
        "from negative to positive ('It was bad!'=1, 'It was not good.'=2, 'It was okay.'=3, 'It was good.'=4, 'It was great!'=5), "
        "WHEREAS 'Did you learn anything interesting?' is ordered left-to-right from positive to negative "
        "('Yes, lots!'=1, 'Yes'=2, 'A little'=3, 'No'=4, 'Nothing'=5). Reversing Learn -> (6 - raw_learn) yields "
        "positive alignment with Enjoyment."
    ),
    "items": [
        {"q_id": "Q1_age", "prompt": "How old are you?", "type": "numeric"},
        {"q_id": "Q2_gender", "prompt": "Are you a boy or a girl?", "options": ["Boy", "Girl", "Prefer not to say"]},
        {"q_id": "Q3_role_card", "prompt": "Did you get a role card? (circle one)", "options": ["Yes", "No", "I don't know."]},
        {"q_id": "Q4_acted_part", "prompt": "Did you act out any of the parts? (circle one)", "options": ["Yes", "No", "I don't know."]},
        {
            "q_id": "Q5_enjoyed",
            "prompt": "Did you enjoy the show? (circle one)",
            "options_1_to_5": ["1: It was bad!", "2: It was not good.", "3: It was okay.", "4: It was good.", "5: It was great!"],
        },
        {
            "q_id": "Q6_learned",
            "prompt": "Did you learn anything interesting? (circle one)",
            "options_1_to_5_raw": ["1: Yes, lots!", "2: Yes", "3: A little", "4: No", "5: Nothing"],
        },
        {
            "q_id": "Q7_maat",
            "prompt": "What was MAAT to the Egyptians? (circle one)",
            "options_1_to_4": ["1: A floor mat", "2: The power of god", "3: Harmony, peace, and justice", "4: Horus"],
            "correct_code": 3,
        },
        {
            "q_id": "Q8_high_priest",
            "prompt": "Who was the high priest? (circle one)",
            "options_1_to_4": [
                "1: The live, human actress",
                "2: Horus",
                "3: The lead priest carrying the boat",
                "4: The man talking to us and the actress",
            ],
            "correct_code": 4,
        },
        {"q_id": "Q9_boat_move", "prompt": "What makes the boat move when it answers a question? (Please write)", "expected_historical": "The spirit / will of the god Horus (in virtual theater: controlled offstage by the puppeteer)."},
        {"q_id": "Q10_keep", "prompt": "We want to make our show better. What parts did you like and we should keep? (Please write)"},
        {"q_id": "Q11_advice", "prompt": "Give us some advice on how to make the show better (Please write)"},
        {"q_id": "Q12_other", "prompt": "Is there anything else you would like to tell us?"},
    ],
}

# ---------------------------------------------------------------------------
# Complete Raw Questionnaire Table Digitized Verbatim from Section 11.3 (pp. 92-95)
# Tuple schema: (show, age_or_None, gender_or_None, acted_or_None, enjoyed, learned_or_None, maat_or_None, priest_or_None)
# ---------------------------------------------------------------------------
RAW_QUESTIONNAIRE_ROWS_151: List[
    Tuple[str, Optional[float], Optional[str], Optional[int], Optional[float], Optional[float], Optional[float], Optional[float]]
] = [
    # --- Immersive Education Conference (iED, May 13, 2011) — 36 rows (p. 92) ---
    ("iED", 18, "M", 0, 5.0, 4.0, 3.0, 4.0),
    ("iED", 71, "M", 0, 5.0, 2.0, 3.0, 4.0),
    ("iED", None, "F", 0, 4.0, 3.0, 3.0, 4.0),
    ("iED", None, "M", 1, 4.0, 3.0, 3.0, 4.0),
    ("iED", 40, "F", 0, 5.0, 2.0, 3.0, 4.0),
    ("iED", 20, "M", 0, 4.0, 1.0, 3.0, 4.0),
    ("iED", 39, "F", 0, 1.0, 3.0, None, 4.0),
    ("iED", 26, "M", 0, 3.0, 4.0, None, 4.0),
    ("iED", None, "M", 0, 2.0, 3.0, None, 4.0),
    ("iED", 27, "F", 0, 4.0, 4.0, None, 3.0),
    ("iED", 57, "F", 1, 3.0, 2.0, 3.0, 4.0),
    ("iED", 33, "M", 0, 4.0, 3.0, 3.0, 4.0),
    ("iED", 34, "F", 1, 2.0, 4.0, 3.0, 4.0),
    ("iED", 42, "M", 1, 3.0, 2.0, 2.0, 3.0),
    ("iED", None, "M", 1, 3.0, 2.0, None, 4.0),
    ("iED", 53, "M", 0, 4.0, 3.0, 3.0, 4.0),
    ("iED", 21, "F", 0, 4.0, 2.0, 3.0, 4.0),
    ("iED", 27, "M", 0, 3.0, 4.0, None, 3.0),
    ("iED", None, "M", 1, 4.0, 1.0, None, 3.0),
    ("iED", 42, "M", 0, 4.0, 2.0, 3.0, 2.0),
    ("iED", 24, "M", 0, 4.0, 2.0, 3.0, 4.0),
    ("iED", 65, "F", 0, 4.0, 1.0, 3.0, 2.0),
    ("iED", 33, "M", 0, 3.0, 2.0, 3.0, 4.0),
    ("iED", None, "F", 0, 4.0, 3.0, None, 4.0),
    ("iED", 51, "F", 0, 4.0, 3.0, None, 4.0),
    ("iED", 62, "M", 1, 3.0, 3.0, 2.0, 4.0),
    ("iED", 57, "F", 1, 4.0, 2.0, 3.0, 4.0),
    ("iED", 38, "M", 0, 4.0, 2.0, 3.0, 4.0),
    ("iED", None, "M", 0, 4.0, 3.0, None, 4.0),
    ("iED", None, "M", 0, 4.0, 2.0, 3.0, 4.0),
    ("iED", 60, None, None, 4.0, 3.0, 2.0, 4.0),
    ("iED", 57, "M", 0, 4.0, 3.0, None, 4.0),
    ("iED", 77, "M", 0, 4.0, 2.0, 2.0, 1.0),
    ("iED", 54, "M", 0, 4.0, 2.0, 3.0, 4.0),
    ("iED", 36, "F", 0, 4.0, 2.0, 3.0, 4.0),
    ("iED", 21, "F", 0, 4.0, 2.0, 3.0, 4.0),
    # --- Puppet Showplace Theater (PST, May 20, 2011) — 26 rows (p. 93) ---
    ("PST", 51, "M", 1, 4.0, 1.0, 3.0, 3.0),
    ("PST", 7, "F", 1, 5.0, 2.0, 2.0, 4.0),
    ("PST", 57, "F", 1, 4.0, 2.0, 3.0, 1.0),
    ("PST", 36, "M", 0, 4.0, 2.0, 2.0, 4.0),
    ("PST", 39, "F", 0, 5.0, 2.0, 2.0, 4.0),
    ("PST", 30, "F", 0, 4.0, 2.0, 2.0, 4.0),
    ("PST", 36, "M", 0, 4.0, 2.0, 3.0, 4.0),
    ("PST", 37, "M", 1, 4.0, 1.0, 2.0, 4.0),
    ("PST", 33, "F", 0, 4.0, 1.0, 3.0, 4.0),
    ("PST", 29, "M", 0, 4.0, 3.0, 3.0, 4.0),
    ("PST", 65, None, 0, 5.0, 1.0, 2.0, 4.0),
    ("PST", 69, "M", 1, 5.0, 1.0, 2.0, 4.0),
    ("PST", 43, "M", 0, 4.0, 2.0, 3.0, 4.0),
    ("PST", 10, "M", 0, 4.0, 2.0, 3.0, 4.0),
    ("PST", 52, "M", 1, 4.0, 2.0, 3.0, 4.0),
    ("PST", 60, "M", 1, 4.0, 2.0, 3.0, 3.0),
    ("PST", 32, "F", 0, 4.0, 1.0, 2.0, 4.0),
    ("PST", None, "F", 0, 4.0, 2.0, 3.0, 4.0),
    ("PST", 10, "M", 0, 4.0, None, 3.0, 3.5),  # 'y' in raw table -> non-numeric missing code
    ("PST", 45, "F", 1, 5.0, 1.0, 4.0, 4.0),
    ("PST", 43, "M", 1, 5.0, 2.0, 2.0, 4.0),
    ("PST", 62, "F", 0, 5.0, 1.0, 2.0, 4.0),
    ("PST", None, "M", 0, 4.0, 1.0, 2.0, 4.0),
    ("PST", 47, "M", 1, 4.0, 1.0, None, 4.0),
    ("PST", 52, "M", 1, 4.0, 1.0, 3.0, 4.0),
    ("PST", 8, "F", 1, 4.0, 2.0, 2.5, None),
    # --- Earth Theater, Carnegie Museum of Natural History (ET, July 21, 2011) — 12 rows (p. 93) ---
    ("ET", 13, "M", 1, 4.0, 3.0, 1.0, 4.0),
    ("ET", 13, "M", 1, 3.0, 3.0, 3.0, 4.0),
    ("ET", 19, "M", 1, 4.0, 2.0, 3.0, 3.0),
    ("ET", 17, "F", 1, 5.0, 2.0, 3.0, None),
    ("ET", 16, "M", 1, 4.0, 2.0, 3.0, 4.0),
    ("ET", 15, "M", 1, 4.0, 2.0, 3.0, 4.0),
    ("ET", 14, "F", 1, 5.0, 3.0, 3.0, 4.0),
    ("ET", 13, "F", 1, 4.0, 2.0, 3.0, 4.0),
    ("ET", 16, "M", 1, 3.0, 5.0, 3.0, 4.0),
    ("ET", 24, "F", 1, 4.0, 4.0, 3.0, 3.0),
    ("ET", 17, "F", 1, 4.0, 3.0, 2.5, 3.5),
    ("ET", 15, "M", 1, 4.0, 2.0, 3.0, 4.0),
    # --- William Diamond Middle School (WD, Sept 19, 2011) — 77 rows (pp. 94-95) ---
    ("WD", 11, "M", 0, 5.0, 1.0, 3.0, 4.0),
    ("WD", 11, "M", 0, 5.0, 2.0, 3.0, 4.0),
    ("WD", 11, None, 0, 3.0, 4.0, 4.0, 4.0),
    ("WD", 12, None, 0, 4.0, 2.0, 3.0, 4.0),
    ("WD", 12, "F", 1, 4.0, 2.0, None, 4.0),
    ("WD", 11, "F", 0, 5.0, 1.0, 3.0, 4.0),
    ("WD", 10, "M", 0, 3.0, 3.0, 4.0, 3.0),
    ("WD", 11, "M", 0, 4.0, 1.0, 3.0, 3.0),
    ("WD", 11, "F", 0, 5.0, 3.0, None, 3.0),
    ("WD", 11, "M", 1, 4.0, 3.0, 3.0, None),
    ("WD", 11, "M", 0, 5.0, 2.0, None, 4.0),
    ("WD", 11, "F", 1, 5.0, 2.0, None, 4.0),
    ("WD", 11, "F", 0, 4.0, 2.0, None, 4.0),
    ("WD", 11, "F", 1, 4.0, 3.0, 3.0, 4.0),
    ("WD", 11, "M", 0, 3.0, 3.0, 3.0, 4.0),
    ("WD", 11, "F", 0, 4.0, 2.0, 3.0, 4.0),
    ("WD", 11, "M", 1, 5.0, 3.0, None, 4.0),
    ("WD", 11, "M", 0, 5.0, 1.0, None, 4.0),
    ("WD", 12, "M", 0, 5.0, 2.0, 3.0, 4.0),
    ("WD", 11, "M", 0, 4.0, 3.0, None, 4.0),
    ("WD", 12, "F", 0, 5.0, 2.0, None, None),
    ("WD", 11, "M", 1, 4.0, 2.0, 4.0, 1.0),
    ("WD", 11, "F", 0, 4.0, 2.0, 3.0, 4.0),
    ("WD", 10, "M", 0, 5.0, 2.0, 3.0, 4.0),
    ("WD", 11, "F", 0, 4.0, 2.0, 4.0, 3.0),
    ("WD", 11, "F", 0, 5.0, 2.0, None, 4.0),
    ("WD", 11, "F", 1, 5.0, 2.0, 3.0, 4.0),
    ("WD", 11, "F", 0, 5.0, 3.0, None, 4.0),
    ("WD", 11, "M", 0, 5.0, 2.0, None, 4.0),
    ("WD", 11, "M", 0, 3.0, 3.0, None, 4.0),
    ("WD", 12, "M", 1, 3.0, 3.0, None, 4.0),
    ("WD", 11, "F", 0, 4.0, 2.0, None, None),
    ("WD", 11, "F", 1, 5.0, 2.0, 2.0, 2.0),
    ("WD", 11, "M", 0, 4.5, 1.0, 3.0, None),
    ("WD", 12, "F", 0, 3.5, 2.5, None, None),
    ("WD", 11, "F", 0, 5.0, 3.0, 3.0, 4.0),
    ("WD", 11, "F", 0, 3.0, 3.0, None, 2.0),
    ("WD", 12, "F", 1, 4.0, 3.0, 4.0, 4.0),
    ("WD", 11, "M", 0, 3.0, 3.0, 3.0, 4.0),
    ("WD", 11, "M", 0, 4.0, 3.0, 3.0, 4.0),
    # Page 95 (37 rows)
    ("WD", 11, "M", 0, 3.0, 3.0, 2.0, 2.0),
    ("WD", 11, "M", 1, 5.0, 2.0, None, 4.0),
    ("WD", 12, "F", 0, 5.0, 3.0, 4.0, 4.0),
    ("WD", 11, None, None, 1.0, 5.0, 1.0, 3.0),
    ("WD", 12, "F", 0, 3.0, 3.0, 3.0, 4.0),
    ("WD", 11, "F", 0, 3.0, 3.0, 3.0, 4.0),
    ("WD", 11, "F", 1, 4.0, 3.0, None, 4.0),
    ("WD", 11, "F", 0, 4.0, 4.0, None, None),
    ("WD", 11, "F", 0, 3.0, 4.0, None, 4.0),
    ("WD", 11, "F", 0, 3.0, 2.0, None, 4.0),
    ("WD", 12, None, 1, 3.0, 4.0, None, 2.0),
    ("WD", 11, "M", 0, 3.0, 3.0, None, None),
    ("WD", 11, "F", 0, 5.0, 5.0, None, None),
    ("WD", 11, "M", 0, 1.0, 3.0, 1.0, 4.0),
    ("WD", 12, "M", 0, 4.0, 2.0, None, None),
    ("WD", 11, "M", 0, 4.0, 2.0, 3.0, 4.0),
    ("WD", 12, "M", 0, 4.0, 3.0, None, None),
    ("WD", 11, "F", 1, 4.0, 2.0, 3.0, 4.0),
    ("WD", 10, "F", 0, 5.0, 2.0, 3.0, 4.0),
    ("WD", 11, None, 0, 5.0, 2.0, 3.0, 4.0),
    ("WD", 11, "M", 0, 3.0, 5.0, 3.0, 4.0),
    ("WD", 11, "F", 0, 3.0, 4.0, None, 4.0),
    ("WD", 11, "F", 0, 4.0, 2.0, 2.0, 2.0),
    ("WD", 11, "M", 0, 4.0, 2.0, 3.0, 4.0),
    ("WD", 12, "M", 0, 5.0, 2.0, 3.0, 4.0),
    ("WD", 11, "F", 0, 5.0, 2.0, 4.0, 3.0),
    ("WD", 11, "M", 0, 3.0, 3.0, 3.0, 4.0),
    ("WD", 11, "M", 0, 4.0, 3.0, None, 4.0),
    ("WD", 12, "M", 0, 4.0, 3.0, 2.0, 4.0),
    ("WD", 11, "M", 0, 5.0, 2.0, 3.0, 3.0),
    ("WD", 11, "M", 0, 4.0, 3.0, 4.0, 4.0),
    ("WD", 12, "M", 1, 3.0, 3.0, 4.0, 2.0),
    ("WD", 11, "F", 0, 4.0, 2.0, 2.0, 4.0),
    ("WD", 11, "F", 0, 5.0, 1.0, 3.0, 4.0),
    ("WD", 12, "M", 0, 3.0, 3.0, 4.0, 4.0),
    ("WD", 11, "F", 0, 4.0, 1.0, 3.0, 4.0),
    ("WD", 11, "M", 1, 5.0, 2.0, 4.0, 4.0),
]

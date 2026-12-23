# The Null File

**A detective game that teaches how to judge a company's test process with TMMi and TAMAR.**

[**▶ Play in the browser**](https://yusuf06p.github.io/Seng440-The-Null-File/) · [User guide (PDF)](The-Null-File-User-Guide.pdf) · English and Turkish · 30 to 45 minutes

![Main menu: a dark city in the rain and a person in a long coat](docs/images/menu.jpg)

> **Playing for the first time?** Open the game first. The user guide and the source code contain the answers.

## The story

It is your first night as an intern. The archive you were told to visit turns out to be a headquarters, and it is under attack. NULL, a secret group, will send a false update to every machine on Earth at midnight. The update comes from Nexora, a company that signs security updates for banks, hospitals, power grids and phones.

NULL broke no locks. It only whispered: *skip it, nobody will check.* You go in to find what was skipped.

![A video call with Ms. B.E. in a red corridor](docs/images/story.jpg)

## What you learn

After the game you can:

1. **Link evidence to a goal.** You read a document and say which TMMi Level 3 goal it is about.
2. **Judge evidence.** You decide whether it supports a practice, shows a weakness or is not enough.
3. **Apply the rules of an assessment.** You use TAMAR for planning, ratings and levels, and choose improvements with a reason.

You need to know the basics of software testing. You do not need to know TMMi.

| Scope | Content | Where in the game |
|---|---|---|
| K4 | 3.1 Test Organization, 3.2 Test Training Program, 3.3 Test Process and Integration | Nexora, floor 1 |
| K5 | 3.4 Non-Functional Testing, 3.5 Peer Reviews | Nexora, floor 2 |
| K6 | TAMAR: planning, evidence, ratings, level decision, improvement | Field tablet, vault, three doors |

All 16 goals of the five process areas appear in a task.

## How it plays

The story has ten chapters in a fixed order. You make 46 decisions. Each one gets feedback with a reason and the page in the official text.

| Sort the evidence | Judge a document |
|---|---|
| ![A scrap of paper and a list of goals](docs/images/sorting.jpg) | ![A document and a question on the tablet](docs/images/document.jpg) |
| Read a scrap of paper and find the TMMi goal it belongs to. | Mark the line that counts, give a verdict and name the rule behind it. |

| Stay out of the light | Break a claim |
|---|---|
| ![Server racks, a searchlight and two guards](docs/images/sneak.jpg) | ![A masked man makes a claim](docs/images/vault.jpg) |
| Get close enough to hear what the NULL agents say. | Face the leader of NULL and answer him with the TAMAR rules. |

You also write an assessment plan, choose the scope and close three gaps at the end.

### Your tools

- **Field tablet.** Short handbooks for TMMi and TAMAR, your findings, and the common mistakes you fell for. Open it at any time.
- **Scan.** Removes wrong choices when you are stuck. The fewer entry questions you get right, the more scans you receive.
- **Second tries.** You can always try again. Only the first try counts in your report.

![The field tablet with the TMMi handbook open](docs/images/tablet.jpg)

### Before and after

Nine questions open the game and nine others close it. After each answer the right choice turns green, a wrong one red, and the reason and page appear; only the first answer counts. The final report compares both tests per skill.

## Controls

| Action | How |
|---|---|
| Choose, continue | Mouse, or Tab and Enter |
| Pause | Pause button, Esc or P |
| Open the handbook | Open tablet |
| Change the language | Main menu or pause menu |
| Continue later | Main menu, Continue |
| Start again | Main menu, New game or Reset progress |

**Sound and light:** the game has rain, thunder, distant gunfire sounds and soft light flashes. It can be played without sound. If your computer is set to reduce motion, the game shows still pictures.

**Privacy:** progress and results stay in your browser. The game sends nothing. It loads its fonts from Google Fonts.

## Run it on your own computer

No installation is needed.

1. Press **Code**, then **Download ZIP**, and unzip the file.
2. Open `index.html` in a browser.

Without internet the game works the same way, with plainer lettering.

## Change the content

The finished game is one file, `index.html`. It is built from the files in `src`.

```
.
├── index.html          the finished game
├── build.py            joins the files in src into index.html
├── build_demo.py       makes demo-local.html from index.html
├── demo-local.html     short version for presentations
├── src
│   ├── data.js         handbook notes, tests, evidence, answers
│   ├── game.js         story, tasks, menus, report
│   ├── world.js        drawn city and corridors, generated sound
│   ├── rooms.js        drawn rooms of headquarters and Nexora
│   ├── style.css       layout and colours
│   ├── lang_tr.json    Turkish texts
│   └── ui_tr.txt       Turkish buttons and labels
├── docs/images         pictures for this page
└── The-Null-File-User-Guide.pdf
```

1. Change a text in `src`, for example a document in `data.js`.
2. If you changed an English sentence, change it in `lang_tr.json` too. The English sentence is the key.
3. Run `python build.py`. You need Python 3 and nothing else.
4. Open the new `index.html`.

The build stops if a sentence has no Turkish version, so the two languages stay the same.

`demo-local.html` is a short version for presentations: every task type keeps two items, and a bar in the corner (Alt+1 to Alt+7, Alt+H hides it) jumps to each part. Run `python build_demo.py` after `python build.py` to make it again.

### How it is made

Plain HTML, CSS and JavaScript, without a framework or library. The scenes are drawn on a canvas, the characters are SVG, and the Web Audio API makes every sound. There are no image or sound files in the game. Progress is kept in the browser's local storage. The game was tested in Google Chrome.

## For instructors

The [user guide](The-Null-File-User-Guide.pdf) has a section for teaching: three ways to use the game in class, how much help to give, how to read the result line, and the answer key. Please do not hand it out before learners have played.

## Fiction and sources

Nexora, NULL, the Keepers and all people in the game are invented, and TMMi has no hidden unit. TMMi and TAMAR are real models of the TMMi Foundation:

- TMMi Foundation, *Test Maturity Model integration (TMMi), Guidelines for Test Process Improvement*, Version 2.0
- TMMi Foundation, *TMMi Assessment Method Application Requirements (TAMAR)*, Release 1.3

The game uses short notes in its own words. Page numbers refer to these editions. The game does not replace the official texts, and its result for Nexora is no formal rating.

Fonts: Big Shoulders Display, Barlow, Share Tech Mono and IBM Plex Mono, under the SIL Open Font License.

---

Course project for SENG 440, Çankaya University, December 2026. Group CO3, team G06.

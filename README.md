# The Null File

A detective game that teaches TMMi and TAMAR. You are an intern on your first night, and you have until midnight to find the gaps in how a company tests its software.

Course project for SENG 440, Çankaya University. Scope: K4, K5 and K6.

- **Language:** English or Turkish, chosen on the main menu
- **Time:** about 40 minutes, alone
- **Needs:** a browser on a computer. Nothing to install
- **Progress:** saved in your own browser. Nothing is sent anywhere

## Play

Open `index.html`, or use the link on the repository page. Headphones help. There are soft light flashes and distant gunfire sounds.

Press Esc or P to pause.

## What you practise

1. Link a piece of evidence to the right TMMi goal.
2. Judge whether evidence supports a practice, shows a weakness, or is not enough.
3. Apply the TAMAR rules on planning, ratings and levels, and choose improvements.

A nine-question test opens and closes the game. The final report shows both scores and explains every answer.

## Source

| File | Contents |
|---|---|
| `index.html` | The finished game, one file |
| `src/data.js` | Handbook notes, tests, evidence, expert answers |
| `src/game.js` | Story, tasks, menus, report |
| `src/world.js`, `src/rooms.js` | Drawn scenes and generated sound |
| `src/style.css` | Layout and colours |
| `src/lang_tr.json`, `src/ui_tr.txt` | Turkish version |
| `build.py` | Puts `src` together into `index.html` |

After a change in `src`, run `python build.py`. It stops if a sentence has no Turkish version.

## References

TMMi Framework v2.0 and TAMAR Release 1.3, TMMi Foundation. Page numbers in the game refer to these editions.

Nexora, the Keepers and NULL are fiction. TMMi is a real model.

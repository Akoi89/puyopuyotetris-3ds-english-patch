# Release notes

The current version is **1.1.9** for the game and **0.3.4** for the DLC. Every version is on the same [release page](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/releases/latest), and the files there are replaced each time.

## What's new

New in 1.1.9:

- **Mission goals have their units back.** A points goal on the Adventure mission card just read "4500", and a level goal just read "10". Now they say "4500 pts" and "Level 10".
- **The Stats screen says what it's counting.** The top line on the Puzzle League and Club pages read "0000 /0000". Now it reads "0000 Wins/0000 Played".
- **"Ready?" is drawn properly.** At the start of a match the "dy" was tiny and the question mark was missing.
- **The Adventure map labels are readable.** The letters of "Game Type" and "Win Condition" ran into each other. A pop-up that said "Chapter 2" now says "Act 2", like the rest of the game.
- **More small pictures are in English,** such as the previews in Solo and Multiplayer Arcade and a heading on one Puzzle League results screen.

New in 1.1.8 and DLC 0.3.4, which came out just before it:

- **DLC voices match the text again.** In two EX chapter 9 scenes the English voice ran one line behind what was on screen, and three lines in EX chapters 8 and 9 were still spoken in Japanese. The Japanese-voice edition never had this.
- **DLC story lines say the right thing.** Some lines in EX chapters 8 to 10 showed only dots, and some belonged to a different scene. They're Sega's own English now.
- **The lessons are easier to follow.** Some lines ran past the edge of their white box, a few instructions told you the wrong thing, and there were typos.
- **Pictures look cleaner.** Some had gone slightly grey, some labels were cut off or spilled over their button, and a few still had Japanese on them.
- **The DLC patch file works from your own dump.** Up to DLC 0.3.3 it couldn't if you followed its readme, because I'd made it from the wrong kind of file. The ready-made DLC was never affected.

If you're on 1.1.8, only the game needs patching again, or the Luma folder downloading again. The DLC stays as it is.

## Version history

- **1.1.9**: units on the mission goals, the wins line on the Stats screen, "Ready?", two map labels and more small pictures.
- **1.1.8 / DLC 0.3.4**: DLC voices and story lines corrected, lesson and hint text fixed, pictures and shop icons cleaned up, club greetings in English, and a DLC patch file that works.
- **1.1.7**: the line a character says when you clear a stage no longer touches the edge of its bubble.
- **1.1.6**: Adventure text no longer runs under the page arrow or past the edge of a mission panel.
- **1.1.5**: line breaks fixed in Tee's profile, the Puzzle League caption and nine Versus quotes.
- **1.1.4**: the Tetris combo bar says "REN" again, because the combo number covered the "COMBO" from 1.1.3.
- **Luma folders uploaded again, 28 October 2026**: the earlier zips were missing about 120 files.
- **DLC 0.3.3**: starts in about 12 seconds instead of a minute and a half. Lines that ran off their boxes in EX chapters 8 to 10 fixed.
- **1.1.3**: chain notice, replay speed hint and the Magic School gate sign in English.
- **1.1.2 / DLC 0.2.11**: over a hundred pictures redrawn from Sega's original art.
- **1.1.1 / DLC 0.2.10**: Sega's own English on the lines that still had the earlier fan translation's wording, gentler story voice levels, and more of Sega's English art.
- **1.1.0 / DLC 0.2.9**: quiet voices raised and crackly story voices replaced.
- **1.0.15**: Adventure text no longer runs past its bubble.
- **1.0.14**: taller bubbles where the last line was cut off.
- **1.0.13 / DLC 0.2.8**: DLC text fits its bubbles, and "Time Up" is redrawn.
- **1.0.12 / DLC 0.2.7**: sharper lettering on the "New Record" card, rank plates and DLC map plates.
- **1.0.11**: error messages matched to the right errors, including the one at first launch.
- **1.0.10 / DLC 0.2.6**: Sega's English logo on the HOME menu.
- **1.0.9**: cleaner battle and DLC voices, after 1.0.8 left them muffled.
- **1.0.8 / DLC 0.2.5**: battle and DLC voices raised to the volume of the Japanese ones.
- **1.0.7 / DLC 0.2.4**: more of Sega's English art, including the Puzzle League ranks.
- **1.0.6**: Sega's English art for the Swap mode logos.
- **1.0.5**: fixed a freeze on the Versus results screen.
- **1.0.4**: boot notice and DLC map plates refitted, and 13 characters' battle voices replaced with better copies.
- **1.0.3**: character select voices, title screen voices and the Endless record card.
- **1.0.2**: more labels and voices in English.
- **1.0.1**: corrections to the text made for this patch.

## What has been tested

1.1.9 runs on an original 3DS with DLC 0.3.4 installed. I haven't gone through every changed screen there. In an emulator, both editions start and the changed screens I could reach look right. [TESTING.md](TESTING.md) has what's been checked and what hasn't.

## Known problems

- The ordinary Custom Install fails on the DLC. Use FBI, or [version 2.1-fork4 of my fork](https://github.com/Akoi89/custom-install/releases/tag/v2.1-fork4) or later.
- The DLC doesn't work in the Azahar emulator.
- The electronic manual and a few pictures, mostly on online screens, are still in Japanese.
- Voices can sound a touch less crisp than on PC.
- Some small labels look cramped.

The full list is in [DETAILS.md](DETAILS.md#still-japanese-or-not-quite-right).

## Files

Which file you need is in the [README](README.md#install), with every [size and hash](README.md#files). Patches need an encrypted dump that's decrypted on the PC, not in GodMode9. The DLC has [its own steps](INSTALL.md#making-the-dlc-yourself).

## Credits

Sega for the game, text and voices. ongo_gablogian and the original translation team, and Partyderp64, for the earlier fan translation this started from. The full credits are in the [README](README.md#credits).

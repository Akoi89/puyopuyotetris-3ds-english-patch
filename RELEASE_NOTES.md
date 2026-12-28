# Release notes

The current version is **1.1.10** for the game and **0.3.4** for the DLC. Every version is on the same [release page](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/releases/latest), and the files there are replaced each time.

## What's new

New in 1.1.10:

- **The logo on the HOME menu looks right.** The "PuyoPuyo" half had a white cloud around its letters, because the English lettering sat on the shape made for the Japanese logo. It has a shape of its own now, which SRKTiberious made in 2019 from Sega's artwork. ok-andy pointed out the problem, tracked that logo down, wrote the first version of the fix and tried it on a 3DS with 1.1.9.

<img src="images/home-logo.png" width="800" alt="The HOME menu logo in 1.1.9, with a white cloud around PuyoPuyo, and in 1.1.10 without it">

Inside the game only the version number on the title screen changed. If you're on 1.1.9, only the game needs patching again. If your Luma folder is already 1.1.9, you can skip this one, since it can't change that logo. If it's older, replace it. The DLC is still 0.3.4, so only install it again if yours is older.

New in 1.1.9:

- **Mission goals have their units back.** A points goal on the Adventure mission card just read "4500", and a level goal just read "10". Now they say "4500 pts" and "Level 10".
- **The Stats screen says what it's counting.** The top line on the Puzzle League and Club pages read "0000 /0000". Now it reads "0000 Wins/0000 Played".
- **"Ready?" is drawn properly.** At the start of a match the "dy" was tiny and the question mark was missing.
- **The Adventure map labels are readable.** The letters of "Game Type" and "Win Condition" ran into each other. A pop-up that said "Chapter 2" now says "Act 2", like the rest of the game.
- **More small pictures are in English,** such as the previews in Solo and Multiplayer Arcade and a heading on one Puzzle League results screen.

## Version history

- **1.1.10**: the white cloud around the English logo on the HOME menu is gone.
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

1.1.10 with English voices is installed on my original 3DS, and the new logo looks right on its HOME menu. The rest of the game is the same as 1.1.9, which runs there with DLC 0.3.4, though I haven't gone through every changed screen. In an emulator, both editions show the logo and start. The Japanese-voice edition of 1.1.10 hasn't been on a console yet. [TESTING.md](TESTING.md) has what's been checked and what hasn't.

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

Sega for the game, text and voices. ongo_gablogian and the original translation team, and Partyderp64, for the earlier fan translation this started from. SRKTiberious for the logo on the HOME menu, and ok-andy for finding the fault in the old one and the logo that fixes it. The full credits are in the [README](README.md#credits).

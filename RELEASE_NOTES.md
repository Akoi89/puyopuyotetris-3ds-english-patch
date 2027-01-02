# Release notes

The current version is **1.1.10** for the game and **0.3.4** for the DLC. Every version so far has used the same [release page](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/releases/latest), tagged v1.0.0, where newer files replaced the older ones.

## <a name="whats-new"></a>1.1.10

- Fixed the HOME Menu logo in the patched `.cia` of both voice editions. The "PuyoPuyo" half had a white cloud around its letters, because the English lettering sat on the shape made for the Japanese logo. It now has its own shape, which SRKTiberious made in 2019 from Sega's artwork. ok-andy pointed out the problem, tracked that logo down, wrote the first version of the fix and tried it on a 3DS with 1.1.9.

<img src="images/home-logo.png" width="800" alt="The HOME Menu logo in 1.1.9, with a white cloud around PuyoPuyo, and in 1.1.10 without it">

Inside the game only the version number on the title screen changed. If you're on 1.1.9, only the game needs patching again. If your Luma folder is already 1.1.9, you can skip this one, since it can't change that logo. If it's older, replace it. The DLC is still 0.3.4, so only install it again if yours is older.

## 1.1.9

- Restored the units on Adventure mission goals. A points goal just read "4500", and a level goal just read "10". Now they say "4500 pts" and "Level 10".
- Restored the missing words at the top of the Puzzle League and Club pages on the Stats screen. "0000 /0000" now reads "0000 Wins/0000 Played".
- Redrew "Ready?" at the start of a match. The "dy" was tiny and the question mark was missing.
- Fixed the "Game Type" and "Win Condition" labels on the Adventure map, where the letters ran into each other.
- Changed a pop-up that said "Chapter 2" to "Act 2", like the rest of the game.
- Translated more small graphics, such as the previews in Solo and Multiplayer Arcade and a heading on one Puzzle League results screen.

## Version history

- **1.1.10**: the white cloud around the English logo on the HOME Menu is gone.
- **1.1.9**: units on the mission goals, the wins line on the Stats screen, "Ready?", two map labels and more small graphics.
- **1.1.8 / DLC 0.3.4**: DLC voices and story lines corrected, lesson and hint text fixed, graphics and shop icons cleaned up, club greetings in English, and a DLC patch file that works.
- **1.1.7**: the line a character says when you clear a stage no longer touches the edge of its bubble.
- **1.1.6**: Adventure text no longer runs under the page arrow or past the edge of a mission panel.
- **1.1.5**: line breaks fixed in Tee's profile, the Puzzle League caption and nine Versus quotes.
- **1.1.4**: the Tetris combo bar says "REN" again, because the combo number covered the "COMBO" from 1.1.3.
- **Luma folders uploaded again, 28 October 2026**: the earlier zips were missing about 120 files.
- **DLC 0.3.3**: starts in about 12 seconds instead of a minute and a half. Lines that ran off their boxes in EX chapters 8 to 10 fixed.
- **1.1.3**: chain notice, replay speed hint and the Magic School gate sign in English.
- **1.1.2 / DLC 0.2.11**: over a hundred graphics redrawn from Sega's original art.
- **1.1.1 / DLC 0.2.10**: Sega's own English on the lines that still had the earlier fan translation's wording, gentler story voice levels, and more of Sega's English art.
- **1.1.0 / DLC 0.2.9**: quiet voices raised and crackly story voices replaced.
- **1.0.15**: Adventure text no longer runs past its bubble.
- **1.0.14**: taller bubbles where the last line was cut off.
- **1.0.13 / DLC 0.2.8**: DLC text fits its bubbles, and "Time Up" is redrawn.
- **1.0.12 / DLC 0.2.7**: sharper lettering on the "New Record" card, rank plates and DLC map plates.
- **1.0.11**: error messages matched to the right errors, including the one at first launch.
- **1.0.10 / DLC 0.2.6**: Sega's English logo on the HOME Menu.
- **1.0.9**: cleaner battle and DLC voices, after 1.0.8 left them muffled.
- **1.0.8 / DLC 0.2.5**: battle and DLC voices raised to the volume of the Japanese ones.
- **1.0.7 / DLC 0.2.4**: more of Sega's English art, including the Puzzle League ranks.
- **1.0.6**: Sega's English art for the Swap mode logos.
- **1.0.5**: fixed a freeze on the Versus results screen.
- **1.0.4**: boot notice and DLC map plates refitted, and 13 characters' battle voices replaced with better copies.
- **1.0.3**: character select voices, title screen voices and the Endless record card.
- **1.0.2**: more labels and voices in English.
- **1.0.1**: corrections to the text made for this patch.

## <a name="what-has-been-tested"></a>Testing

1.1.10 with English voices is installed on my original 3DS, and the new logo looks right on its HOME Menu. The rest of the game is the same as 1.1.9, which runs there with DLC 0.3.4, though I haven't gone through every changed screen. In an emulator, both editions show the logo and start. The Japanese-voice edition of 1.1.10 hasn't been on a console yet. [TESTING.md](TESTING.md) has what's been checked and what hasn't.

## <a name="known-problems"></a>Known issues

- The standard Custom Install can't install the DLC. Use FBI, or [version 2.1-fork4 of my fork](https://github.com/Akoi89/custom-install/releases/tag/v2.1-fork4) or later.
- The DLC doesn't work in the Azahar emulator.
- The electronic manual and a few graphics, mostly on online screens, are still in Japanese.
- The alternate battle voices that come with the DLC, for 12 characters, are still Sega's Japanese recordings in both editions. I found this in the files and haven't checked it in the game.
- Voices can sound slightly less crisp than on PC.
- Some small labels look cramped.

The full list is in [DETAILS.md](DETAILS.md#still-japanese-or-not-quite-right).

## Files

The [README](README.md#japanese-voices) lists which file you need, with every [size and hash](README.md#files). Patches need an encrypted dump that's decrypted on the PC, not in GodMode9. The DLC has [its own steps](INSTALL.md#making-the-dlc-yourself).

## Credits

Sega for the game, text and voices. ongo_gablogian and the original translation team, and Partyderp64, for the earlier fan translation this started from. SRKTiberious for the logo on the HOME Menu, and ok-andy for finding the fault in the old one and the logo that fixes it. The full credits are in the [README](README.md#credits).

# Testing

This page covers version 1.1.10 and DLC 0.3.4. The installation steps are in the [README](README.md#installation).

## <a name="finished"></a>Tested

- 1.1.10 on an original 3DS: the new logo looks right on the HOME Menu. That was the English-voice edition, and the logo is all I've checked in 1.1.10 there so far. Apart from the logo and the version number, the game's files are the same as in 1.1.9.
- 1.1.10 on the Azahar emulator, with a US HOME Menu: both editions show the new logo and start. The English-voice one says ENG 1.1.10 on the title screen, and the Japanese-voice one has the same title graphic in its files.
- 1.1.9 on an original 3DS, with DLC 0.3.4 installed: the game runs. That was the English-voice edition.
- 1.1.9 on the Azahar emulator: both editions start and show ENG 1.1.9. In the English-voice one I looked at the Adventure mission card, the Stats screen, "Ready?" and the Solo Arcade menus, and read parts of nine story scenes from Acts 2 to 7, including the one that opens each act. I got to them with test copies that start the story at a later scene. No line I saw left its bubble.
- The lessons, in the emulator on 1.1.8: I went through all of them to the last page.
- The DLC's opening scenes in EX chapters 8 to 10, in the emulator. The DLC doesn't run there as released, so I put its files over Sega's own DLC for this.
- Earlier versions on consoles: a New 3DS, a New 3DS XL and an original 3DS. Between them they've covered matches, the story as far as stage 4-1, EX chapter 8 on a test build and the start of EX chapter 10. Players' photos started the text fixes in 1.1.5, 1.1.6 and 1.1.7.
- The Japanese-voice edition on a New 3DS XL, on an earlier version.
- The files: 1.1.10 was compared with 1.1.9, 1.1.9 with 1.1.8, and 1.1.8 and DLC 0.3.4 with the versions before them, and only the planned files differ. Every patch zip is unpacked and applied, and has to give the released file. The three DLC chapters' English voices were each matched to Sega's PC recording of the same line.

## <a name="not-finished"></a>Untested areas

- The screens changed in 1.1.8 and 1.1.9 haven't been gone through one by one on a console.
- The story after stage 4-1, EX chapter 9, and EX chapter 10 after its first stage haven't been played through on a console with any version, as far as I know.
- The current Luma folder hasn't been started on a console. The one report I have, from a New 2DS XL, was about an older zip with files missing. The current Japanese-voice edition hasn't been started on a console either, and the logo hasn't been looked at on a Japanese HOME Menu.
- Nobody has told me yet how the voices sound on a console since I changed their volume in 1.1.0 and 1.1.1.
- I haven't seen the changed graphics on the Multiplayer Arcade menu, the pop-up that says "Act 2", or the corrected voice lines in EX chapter 9.
- The DLC's alternate battle voices for 12 characters are still Japanese in the files of both editions. I haven't checked them in the game.
- Online screens can't be checked any more, because the servers closed in 2024. Their text and graphics were only checked outside the game.
- Starting a local multiplayer game and backing out crashed the emulator. It looks like the emulator's own fault, but I haven't tried it on a console.

## Reports

If anything looks wrong, tell me in [issue 1](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/issues/1) or open a new one. Say which screen it was, which voice edition you have, and whether you use the patched `.cia` or the Luma folder. A photo helps more than a description, and duplicate reports are fine.

The most useful reports are about:

- anything blank, like a menu label or a line that shows nothing
- text that runs out of its box, or sits too high or too low in it
- a voice that's silent, cut off, or says something other than the text
- anything that crashes or doesn't load

What's still Japanese, or known to look a little off, is listed in [DETAILS.md](DETAILS.md#still-japanese-or-not-quite-right). The measurements behind each version are in [BUILD_NOTES.md](BUILD_NOTES.md#testing-record).

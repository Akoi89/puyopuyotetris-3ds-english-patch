# <a name="puyo-puyo-tetris-3ds-english-patch"></a>Puyo Puyo Tetris - English Patch for Nintendo 3DS

The Nintendo 3DS version of *Puyo Puyo Tetris* was only released in Japan. This patch gives it Sega's official English localization from the Steam release: the Adventure story with its voice acting, the battle voices, the menus and lessons, and the three DLC story chapters.

There are two editions, one with English voices and one with Japanese voices. Both have the same English text and graphics, and both need your own copy of the Japanese game.

<a name="-download-1110"></a>**[Download 1.1.10](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/releases/latest)** | [Installation](#installation) | [Changelog](RELEASE_NOTES.md) | [Report a bug](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/issues/1)

## <a name="japanese-voices"></a>Voice editions

| | English voices | Japanese voices |
|---|---|---|
| Patch for the game, 1.1.10 | `PuyoPuyoTetris-Base-xdelta.zip` | `PuyoPuyoTetris-JP-voices-xdelta-patches-1.1.10.zip` |
| DLC 0.3.4, ready to install | `PuyoPuyoTetris-DLC-patched.cia` | `PuyoPuyoTetris-DLC-JP-voices-0.3.4.cia` |
| Luma folder, instead of patching the game | `PuyoPuyoTetris-LayeredFS.zip` | `PuyoPuyoTetris-JP-voices-LayeredFS.zip` |
| Steps | [Installation](#installation) | [Install guide](INSTALL.md#japanese-voices) |

All of these are on the [release page](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/releases/latest). The release tag still says v1.0.0, but the files on it are the current ones: 1.1.10 for the game and 0.3.4 for the DLC. Install one edition or the other, not both. The DLC is optional.

The current Japanese-voice edition and the current Luma folders haven't been run on a console yet.

Two other files are on that page: `PuyoPuyoTetris-DLC-xdelta.zip` is for patching your own DLC dump, and `PuyoPuyoTetris-xdelta-patches-1.1.10.zip` has the English-voice game and DLC patches together.

## Screenshots

<p>
  <img src="images/title.png" width="400" alt="The Puyo Puyo Tetris title screen with ENG 1.1.10 on the pink strip under the logo">
  <img src="images/match.png" width="400" alt="A Tetris against Puyo Puyo match in progress">
</p>

| Japanese 3DS version | With the patch |
|---|---|
| <img src="images/story-before.png" width="400" alt="Ringo in the opening scene, speaking Japanese"> | <img src="images/story-after.png" width="400" alt="The same line in English: Like if all my friends just came bursting outta the sky!"> |
| <img src="images/mission-before.png" width="400" alt="The first mission card in Japanese"> | <img src="images/mission-after.png" width="400" alt="The same card in English: Your Mission: Beat Ringo!"> |

## <a name="what-you-get"></a>Features

- Sega's English text in Adventure mode, menus, lessons and character profiles, wherever the PC version has the same line.
- English voice acting for the Adventure story and the title call.
- English battle voices for all 24 characters, plus the 12 alternate voices sold in the in-game shop. The DLC's alternate voices are [still in Japanese](#known-issues).
- Three extra DLC story chapters, EX chapters 8 to 10, with English text and, in the English-voice edition, English voices. The DLC's shop icons are translated too.
- Faster startup with the DLC installed. Sega's DLC has 701 parts and 644 of them are empty, so this version leaves those out. On one console, a player timed the game's start at 11.8 seconds instead of 91.9, using a test build with the same parts as this DLC.
- Translated graphics, including buttons, labels, results screens and the HOME Menu logo, using Sega's own English art where the PC version has it.

Some screens don't exist on PC, such as the prologue, the online clubs and the error messages. Their text was made for this patch, and so were many of the labels in the graphics.

## <a name="what-you-need"></a>Requirements

- A modded 3DS with GodMode9 and FBI. The usual modding guide installs both.
- The **Japanese** version of the game, title ID `0004000000101200`, installed on your SD card. You also need Sega's Japanese v1.2.0 update from the eShop, which you can install now or in step 8. I haven't tried these steps with a cartridge.
- About 1.3 GB free on your SD card, for the two `.cia` files you copy over and the installed game and DLC. You can delete the `.cia` files afterwards.
- A Windows PC for the main installation. The [Luma folder](#luma-folder) doesn't need any patching on a PC.
- [Batch CIA 3DS Decryptor](https://gbatemp.net/download/batch-cia-3ds-decryptor.35098/).

> [!IMPORTANT]
> **Dump the game as an encrypted CIA and decrypt it on the PC, not in GodMode9.** GodMode9's own decrypt gives you a file of the right size with different bytes in it, and the patch will refuse it.

## <a name="install"></a>Installation

These steps are for the English-voice edition. If you already have an older version, read [Updating](#updating) first.

The game and the DLC are prepared differently. You patch the game yourself in steps 1 to 6, while the DLC is a ready-made `.cia` that you only install. To patch your own DLC dump instead, follow the [separate DLC steps](INSTALL.md#making-the-dlc-yourself). Don't run the DLC through the decryptor.

Leave the Japanese game installed the whole time. The patched one installs over it and keeps your save.

1. Hold Start while you turn on the 3DS to open GodMode9. If a menu comes up first, pick GodMode9. Press HOME, choose Title manager, then the SD card, and find the game itself (`0004000000101200`), not its update or DLC. Press A on it, then Manage Title, then **Build CIA (legit)**. Don't pick Build CIA (standard), because that one decrypts. The file ends up in `gm9/out` on the SD card.
2. Turn off the 3DS, put the SD card in your PC and copy the file over. Check that its size is 475,202,624 bytes (right click, Properties, the Size line). If it's different, stop and see [Getting the right dump](INSTALL.md#getting-the-right-dump).
3. Extract Batch CIA 3DS Decryptor to a new folder, put the `.cia` in it and run `Batch CIA 3DS Decryptor.bat`. You should end up with a file ending in `-decrypted.cci`, 475,189,248 bytes. If it's missing or a different size, stop and see [More fixes](INSTALL.md#more-fixes). Keep this file, because every later update needs it.
4. From the [latest release](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/releases/latest), download `PuyoPuyoTetris-Base-xdelta.zip` and, if you want the DLC in English, `PuyoPuyoTetris-DLC-patched.cia`, which is ready to install.
5. Extract the zip to another new folder. It has the patch and `xdelta3.exe` in it. Copy the `-decrypted.cci` into that folder and rename the copy to `game.cci`. If Windows hides file extensions, type only `game`. Open the folder in File Explorer, click the address bar, type `cmd.exe` and press Enter. Run this in the Command Prompt window that opens. It prints nothing when it works, so wait until the prompt comes back.

   ```bat
   xdelta3.exe -d -s game.cci PuyoPuyoTetris-EN-voices-1.1.10.xdelta PuyoPuyoTetris-EN-voices-1.1.10.cia
   ```

6. Check the SHA-256 of the new file in the same window. It has to be `041d76cd84a009d89a7036ffc9ab260e5389e3148a03112b6c52e649cafc8653`. If it isn't, don't install the file, and see [More fixes](INSTALL.md#more-fixes).

   ```bat
   certutil -hashfile PuyoPuyoTetris-EN-voices-1.1.10.cia SHA256
   ```

7. Copy `PuyoPuyoTetris-EN-voices-1.1.10.cia`, and the DLC if you downloaded it, anywhere on your SD card. If you have a folder called `luma/titles/0004000000101200` on the card, add `-backup` to its name, because its files would load over the patch. Put the card back in the 3DS.
8. Open FBI, choose SD, press A on the patched game and pick **Install CIA**. If you don't have Sega's v1.2.0 update yet, install that next. If you do, leave it as it is. Then, if you downloaded it, install the DLC the same way. **Use FBI for the DLC**, because the standard Custom Install can't install it.
9. Start the game. The pink strip under the logo should say **ENG 1.1.10**.

### <a name="other-ways-to-install-and-play"></a>Other installation options

- <a name="luma-folder"></a>**Luma folder:** Luma3DS loads the English files from your SD card over the Japanese game, with no dumping or patching. Deleting the folder undoes it. The HOME Menu logo stays Japanese, and the DLC is still a separate install. [Steps](INSTALL.md#luma-folder). Don't use it together with the patched `.cia`.
- **Azahar:** the patched game runs in this emulator, but the DLC doesn't. Installing it crashed the one version I tried.

## <a name="updating-from-an-older-version"></a>Updating

You need the original `.cci` you patched last time. An already patched `.cia` won't work as the source, and neither will a dump taken while the English version is installed. If you no longer have the original, see [Getting the original back](INSTALL.md#getting-the-original-back).

Patch that `.cci` again from step 4, or with the [Japanese-voice steps](INSTALL.md#japanese-voices), check the hash and install the new `.cia` over the old one. Don't delete the game first.

If your DLC is older than 0.3.4, or you aren't sure, install the new one over it. If it's already 0.3.4 with the voices you want, leave it. The two voice editions each have their own DLC file.

If your Luma folder is already 1.1.9, you can skip 1.1.10, because the folder can't change the HOME Menu logo. If it's older, delete the old `romfs` folder inside `luma/titles/0004000000101200` and copy the new one in.

## <a name="if-something-goes-wrong"></a>Troubleshooting

- **"Target window checksum mismatch", or the patch is refused:** the source isn't the file the patch was made from, usually because GodMode9 decrypted it. See [Getting the right dump](INSTALL.md#getting-the-right-dump).
- **The title screen doesn't say ENG 1.1.10:** check that the installation finished. If you installed the patched `.cia`, also check for a leftover `luma/titles/0004000000101200` folder.
- **The DLC shows as Failed in Custom Install:** the standard Custom Install can't install it. Use FBI, or [version 2.1-fork4 of my Custom Install fork](https://github.com/Akoi89/custom-install/releases/tag/v2.1-fork4) or later.
- **English and Japanese are mixed with the Luma folder:** zips from before 28 October 2026 were missing about 120 files. Download the current one and [replace the old `romfs` folder](#updating).

See the [install guide](INSTALL.md#more-fixes) for more.

## <a name="known-problems"></a>Known issues

- The electronic manual, opened from the HOME Menu, is still in Japanese.
- The alternate battle voices that come with the DLC, for 12 characters, are still Sega's Japanese recordings in both editions. I found this in the files and haven't checked it in the game.
- A few graphics still have Japanese on them, mostly on online screens. The name entry keyboards are Japanese on purpose.
- Voices can sound slightly less crisp than on PC, because they had to be re-encoded for the 3DS.
- Some small labels look cramped, because the English is longer than the original Japanese.

[DETAILS.md](DETAILS.md#still-japanese-or-not-quite-right) has the full list.

## <a name="testing-and-reports"></a>Testing and bug reports

Version 1.1.9 with English voices runs on my original 3DS with DLC 0.3.4, though I haven't gone through every changed screen. Version 1.1.10 only changes the HOME Menu logo and the version number, and the logo looks right on the same console. In Azahar, both voice editions start and show the new logo. Players on consoles have reached stage 4-1 in the story, played EX chapter 8 on a test build, and started EX chapter 10.

The story after stage 4-1, EX chapter 9, the rest of EX chapter 10, the current Luma folders and the current Japanese-voice edition haven't been checked on a console. The online screens can't be tested, since the servers have closed. [TESTING.md](TESTING.md) has the details.

If something looks wrong, tell me in [issue 1](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/issues/1) or open a new one. Say which screen it was, which voice edition you have, and whether you use the patched `.cia` or the Luma folder. Add a photo if you can.

## <a name="checking-a-download"></a><a name="files"></a>File sizes and hashes

These are the sizes of your own files. The hash of the `.cci` differs from one dump to the next, so only the size is listed, and a matching size alone doesn't prove the file is right.

| Source | Size (bytes) |
|---|---:|
| Your encrypted dump of the game (`.cia`) | 475,202,624 |
| Once decrypted (`.cci`) | 475,189,248 |

These are the current downloads. Earlier versions used some of the same file names on the same release page, so an older download won't match.

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| `PuyoPuyoTetris-Base-xdelta.zip` | 169,005,142 | 9d2b9bb49d4ca46c3d52ff44f60d5e89a418e196b304e93f24c3b59adfdaae8a |
| `PuyoPuyoTetris-DLC-patched.cia` | 98,583,424 | 95ff9533b938d7bd6f770cd82d431abab297a6265340042b7b7b9d57d2576634 |
| `PuyoPuyoTetris-DLC-xdelta.zip` | 33,998,589 | 0c91ef2a787fb2aa61412f21c4cabe51eac6e7748161a5fe1f63e0832739f2cf |
| `PuyoPuyoTetris-xdelta-patches-1.1.10.zip` (game and DLC patches together) | 202,850,952 | 90cea22c72feb945623d0afd3a9926a5b94b57015ca418a850edcebb36190407 |
| `PuyoPuyoTetris-LayeredFS.zip` | 184,388,609 | e3f27bec075aba116dbcd8e5f1b85029f864fd0865fcd3496dae77996e38b08c |
| `PuyoPuyoTetris-JP-voices-xdelta-patches-1.1.10.zip` | 11,588,091 | 6c9c0087624e28f3f0170303ea6810211aefd492a9f025f47802a5fe29124571 |
| `PuyoPuyoTetris-JP-voices-LayeredFS.zip` | 21,818,989 | a58586288c0f94d4de6538603ce7f2c69b46ffe268b8b357f7a6195e03bf6db8 |
| `PuyoPuyoTetris-DLC-JP-voices-0.3.4.cia` | 102,921,088 | 142747ea70f74a5b46b188b18394a6555ec8f079bd4f704d9d32442f54b54836 |

These are the patched games you should end up with. They aren't posted anywhere, since each is a whole copy of the game.

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| `PuyoPuyoTetris-EN-voices-1.1.10.cia` | 514,511,936 | 041d76cd84a009d89a7036ffc9ab260e5389e3148a03112b6c52e649cafc8653 |
| `PuyoPuyoTetris-JP-voices-1.1.10.cia` | 490,886,208 | 42ac9772312c29b430a72ec8e31ad9714b0c0c97616a31c6c2b5326031146c7c |

## <a name="how-it-works"></a><a name="all-the-documents"></a>Documentation

- [INSTALL.md](INSTALL.md): full install guide, with the Luma folder, the Japanese-voice edition, the DLC patch and more fixes
- [RELEASE_NOTES.md](RELEASE_NOTES.md): changes in each version
- [TESTING.md](TESTING.md): what has and hasn't been tested
- [DETAILS.md](DETAILS.md): changes by area, what's still Japanese, and what each tool does
- [BUILD_NOTES.md](BUILD_NOTES.md): full technical record of every version

The tools are in [`tools/`](tools/) and the text made for this patch is in [`translations/`](translations/). The patch is also listed on [romhacking.net](https://www.romhacking.net/translations/7714/).

## Credits

- **Sega:** the game, and the English text, voices and art from the PC version.
- **ongo_gablogian and the original translation team:** the English Adventure story and the first English menus, which first made the game playable in English.
- **Partyderp64:** the `PPT3dsENG_0.3dx` build, which added English story voices to that translation. This patch started from it. Since then much of it has been redone or replaced with Sega's own text, voices and art.
- **SRKTiberious:** the English logo on the HOME Menu, shape and texture, made in 2019 from Sega's artwork.
- **ok-andy:** found what was wrong with the old logo, tracked down SRKTiberious's logo, wrote the first version of the fix and tried it on a 3DS with 1.1.9.
- **Tools:** xdelta3 (Joshua MacDonald), 3dstool, ctrtool, Batch CIA 3DS Decryptor, Luma3DS and Azahar. Some of the tooling comes from my [TGAA 3DS patch](https://github.com/Akoi89/tgaa-3ds-english-patch).

### AI assistance

The tooling was written with LLM assistance (Claude, through Claude Code). I directed the work and decided which changes to include.

Most of the text and the voices come from Sega's PC version. Claude drafted about 400 lines for screens the PC version doesn't have, and Gemini reviewed them. Claude also worded many of the labels in the graphics, which were redrawn with scripts.

## License

The tools and documents here are GPL-3.0-or-later; see [LICENSE](LICENSE) and [NOTICE](NOTICE). That doesn't cover Sega's game content, the files that come from the earlier fan translation, or SRKTiberious's logo.

*Puyo Puyo Tetris* is © Sega, and Tetris is a trademark of Tetris Holding. This is an unofficial fan patch and isn't affiliated with or endorsed by either. Sega's own English release is available on PC and current consoles.

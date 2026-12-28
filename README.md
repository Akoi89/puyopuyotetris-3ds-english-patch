# Puyo Puyo Tetris: 3DS English patch

Sega's official English text and voices from the Steam release of *Puyo Puyo Tetris*, carried onto the Japanese 3DS version, DLC included. The 3DS game never came out in English. You need your own copy of the game.

### [⬇ Download 1.1.10](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/releases/latest)

<p>
  <img src="images/title.png" width="400" alt="The Puyo Puyo Tetris title screen with ENG 1.1.10 on the pink strip under the logo">
  <img src="images/match.png" width="400" alt="A Tetris against Puyo Puyo match in progress">
</p>

| Japanese 3DS version | With the patch |
|---|---|
| <img src="images/story-before.png" width="400" alt="Ringo in the opening scene, speaking Japanese"> | <img src="images/story-after.png" width="400" alt="The same line in English: Like if all my friends just came bursting outta the sky!"> |
| <img src="images/mission-before.png" width="400" alt="The first mission card in Japanese"> | <img src="images/mission-after.png" width="400" alt="The same card in English: Your Mission: Beat Ringo!"> |

## What you get

- **English text.** The story, menus, lessons, character profiles and nearly everything else, in Sega's own words wherever the PC version has the same line.
- **English voices.** The Adventure story, the battle voices of all 37 characters and the title call. If you'd rather keep the Japanese voices, there's an [edition for that](#japanese-voices).
- **The DLC.** Its three story chapters in English, text and voices, plus the shop icons. It also starts much faster: about 12 seconds, against a minute and a half with Sega's DLC, on the one console where it was timed.
- **English pictures.** Buttons, labels, results screens and the logo on the HOME menu, with Sega's own English art where the PC version has it.

It isn't a new translation. The text made for this patch is for screens the PC version doesn't have, such as the prologue, the online clubs and the error messages, and for many of the labels drawn into pictures.

New in 1.1.10: the white cloud around "PuyoPuyo" in the HOME menu logo is gone. 1.1.9 filled in missing words on the Adventure mission card and the Stats screen, redrew "Ready?" and put more small pictures in English. The [release notes](RELEASE_NOTES.md) have the full list.

## What you need

- A modded 3DS with GodMode9 and FBI. You have both if you followed the usual modding guide.
- The **Japanese** version of the game, title ID `0004000000101200`, installed on your SD card, and Sega's v1.2.0 update for it, which is the normal eShop one. I haven't tried these steps with a cartridge.
- About 1.3 GB free on your SD card, for the two `.cia` files you copy over and the installed game and DLC. You can delete the `.cia` files afterwards.
- A Windows PC for the main install. The [Luma folder](#luma-folder) doesn't need any patching on a PC.
- [Batch CIA 3DS Decryptor](https://gbatemp.net/download/batch-cia-3ds-decryptor.35098/).

> [!IMPORTANT]
> **Dump the game as an encrypted CIA and decrypt it on the PC, not in GodMode9.** GodMode9's own decrypt gives you a file of the right size with different bytes in it, and the patch will refuse it.

## Install

Already playing an older version? Read [Updating](#updating-from-an-older-version) first.

1. Hold Start while you turn on the 3DS to open GodMode9. If a menu comes up first, pick GodMode9. Press HOME, choose Title manager, then the SD card, and find the game itself (`0004000000101200`), not its update or DLC. Press A on it, then Manage Title, then **Build CIA (legit)**. Don't pick Build CIA (standard), because that one decrypts. The file ends up in `gm9/out` on the SD card.
2. Copy it to your PC and check its size. Mine is 475,202,624 bytes (right click, Properties, the Size line). If yours isn't, stop and see [Getting the right dump](INSTALL.md#getting-the-right-dump). If it is, you can delete the one on the card.
3. Extract Batch CIA 3DS Decryptor to a new folder, put the `.cia` in it and run `Batch CIA 3DS Decryptor.bat`. You should end up with a file ending in `-decrypted.cci`, 475,189,248 bytes.
4. From the [latest release](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/releases/latest), download `PuyoPuyoTetris-Base-xdelta.zip` and `PuyoPuyoTetris-DLC-patched.cia`. The second one is the English DLC, ready to install.
5. Extract the zip to another new folder, put the `-decrypted.cci` in it and rename that to `game.cci`. If Windows hides file extensions, type only `game`. Open the folder in File Explorer, click the address bar, type `cmd` and press Enter. In the black window, run this. It prints nothing when it works.

   ```bat
   xdelta3.exe -d -s game.cci PuyoPuyoTetris-EN-voices-1.1.10.xdelta PuyoPuyoTetris-EN-voices-1.1.10.cia
   ```

6. Check the new file in the same window. The line of letters and numbers has to be `041d76cd84a009d89a7036ffc9ab260e5389e3148a03112b6c52e649cafc8653`. If it isn't, don't install the file, and see [More fixes](INSTALL.md#more-fixes).

   ```bat
   certutil -hashfile PuyoPuyoTetris-EN-voices-1.1.10.cia SHA256
   ```

7. Copy `PuyoPuyoTetris-EN-voices-1.1.10.cia` and `PuyoPuyoTetris-DLC-patched.cia` anywhere on your SD card. If you have a folder called `luma/titles/0004000000101200` on the card, delete or rename it, because its files would hide the patch. Put the card back in the 3DS.
8. Open FBI, choose SD, press A on the patched game and pick **Install CIA**. It goes on top of the Japanese one, so don't delete that, and your save carries over. If you don't have Sega's v1.2.0 update yet, install that next. Then install the DLC the same way. **Use FBI for the DLC**, because the ordinary Custom Install fails on it.
9. Start the game. The pink strip under the logo should say **ENG 1.1.10**.

## If something goes wrong

- **"Target window checksum mismatch", or the patch is refused:** it's nearly always the dump, not the patch. See [Getting the right dump](INSTALL.md#getting-the-right-dump).
- **The title screen doesn't say ENG 1.1.10:** check that the install finished and that there's no leftover Luma folder for this game.
- **The DLC shows as Failed in Custom Install:** the file is fine. Install it with FBI, or with [version 2.1-fork4 of my Custom Install fork](https://github.com/Akoi89/custom-install/releases/tag/v2.1-fork4) or later.
- **You see a mix of English and Japanese with the Luma folder:** zips from before 28 October 2026 were missing about 120 files. Download it again.

[More fixes are here](INSTALL.md#more-fixes).

## Updating from an older version

Patch the same original `.cci` you used last time and install the new `.cia` over the old one. Don't delete the game first. An already patched `.cia` won't work as the source, and neither will a dump taken while the English version is installed. If you no longer have the original, see [Getting the original back](INSTALL.md#getting-the-original-back).

If your DLC is older than 0.3.4, install the new one over it. If it's already 0.3.4, leave it. With the Luma folder, delete the old `romfs` folder inside `luma/titles/0004000000101200` and copy the new one in.

## Other ways to install and play

- <a name="luma-folder"></a>**A Luma folder:** Luma3DS loads the English files from your SD card over the Japanese game. There's no dumping or patching, and deleting the folder undoes it. The logo on the HOME menu stays Japanese, and the DLC is still a separate install. I haven't run the current folder on a console yet. [Steps are here](INSTALL.md#luma-folder).
- <a name="japanese-voices"></a>**Japanese voices:** the same English text and pictures with every voice left in Japanese. Install one edition or the other, not both. [Steps are here](INSTALL.md#japanese-voices).
- **Making the DLC yourself:** if you'd rather patch your own DLC dump than download it ready made, [the steps are here](INSTALL.md#making-the-dlc-yourself). They aren't the same as for the game.
- **Azahar:** the patched game runs in this emulator, but the DLC doesn't. It crashed the one version I tried.

Don't use the Luma folder and the patched `.cia` at the same time.

## Known problems

- **The electronic manual is still in Japanese.** That's the one you open from the HOME menu.
- **A few pictures still have Japanese on them,** mostly on online screens. The name entry keyboards are Japanese on purpose.
- **Voices can sound a touch less crisp than on PC,** because they had to be converted again for the 3DS.
- **Some small labels look cramped.** The English is longer than the Japanese the boxes were drawn for.

The [full list](DETAILS.md#still-japanese-or-not-quite-right) is on the details page.

## Testing and reports

1.1.10 with English voices is installed on my original 3DS, and the new logo looks right on its HOME menu. Everything else in it is the same as 1.1.9, which runs there with the DLC installed, though I haven't gone through every changed screen. In the Azahar emulator, both editions show the logo and start. On earlier versions, players have gone through the story as far as stage 4-1 and played some of the DLC. The rest of the story, the online screens, the current Luma folder and the current Japanese-voice edition haven't been checked on a console. [TESTING.md](TESTING.md) has the details.

If something looks wrong, tell me in [issue 1](https://github.com/Akoi89/puyopuyotetris-3ds-english-patch/issues/1), or open a new one. Say which screen it was. A photo helps most, and it's fine if somebody has reported it already.

## <a name="checking-a-download"></a><a name="files"></a>File sizes and hashes

Your own files. The hash of the `.cci` differs from one dump to the next, so only the size is listed, and a matching size alone doesn't prove the file is right.

| Source | Size |
|---|---:|
| Your encrypted dump of the game (`.cia`) | 475,202,624 |
| Once decrypted (`.cci`) | 475,189,248 |

The downloads. New versions replace these files on the same release page, so an older download won't match.

| File | Size | SHA-256 |
|---|---:|---|
| `PuyoPuyoTetris-Base-xdelta.zip` | 169,005,142 | 9d2b9bb49d4ca46c3d52ff44f60d5e89a418e196b304e93f24c3b59adfdaae8a |
| `PuyoPuyoTetris-DLC-patched.cia` | 98,583,424 | 95ff9533b938d7bd6f770cd82d431abab297a6265340042b7b7b9d57d2576634 |
| `PuyoPuyoTetris-DLC-xdelta.zip` | 33,998,589 | 0c91ef2a787fb2aa61412f21c4cabe51eac6e7748161a5fe1f63e0832739f2cf |
| `PuyoPuyoTetris-xdelta-patches-1.1.10.zip` (game and DLC patches together) | 202,850,952 | 90cea22c72feb945623d0afd3a9926a5b94b57015ca418a850edcebb36190407 |
| `PuyoPuyoTetris-LayeredFS.zip` | 184,388,609 | e3f27bec075aba116dbcd8e5f1b85029f864fd0865fcd3496dae77996e38b08c |
| `PuyoPuyoTetris-JP-voices-xdelta-patches-1.1.10.zip` | 11,588,091 | 6c9c0087624e28f3f0170303ea6810211aefd492a9f025f47802a5fe29124571 |
| `PuyoPuyoTetris-JP-voices-LayeredFS.zip` | 21,818,989 | a58586288c0f94d4de6538603ce7f2c69b46ffe268b8b357f7a6195e03bf6db8 |
| `PuyoPuyoTetris-DLC-JP-voices-0.3.4.cia` | 102,921,088 | 142747ea70f74a5b46b188b18394a6555ec8f079bd4f704d9d32442f54b54836 |

The patched game you should end up with. It isn't posted anywhere, since it's a whole copy of the game; the hash lets you check yours.

| File | Size | SHA-256 |
|---|---:|---|
| `PuyoPuyoTetris-EN-voices-1.1.10.cia` | 514,511,936 | 041d76cd84a009d89a7036ffc9ab260e5389e3148a03112b6c52e649cafc8653 |
| `PuyoPuyoTetris-JP-voices-1.1.10.cia` | 490,886,208 | 42ac9772312c29b430a72ec8e31ad9714b0c0c97616a31c6c2b5326031146c7c |

## <a name="how-it-works"></a>All the documents

- [INSTALL.md](INSTALL.md): the longer install guide, with the Luma folder, the Japanese-voice edition, the DLC patch and more fixes
- [RELEASE_NOTES.md](RELEASE_NOTES.md): what the patch does and what each version changed
- [TESTING.md](TESTING.md): what's been tested and what hasn't
- [DETAILS.md](DETAILS.md): what was changed screen by screen, what's still Japanese, and what each tool does
- [BUILD_NOTES.md](BUILD_NOTES.md): the full technical record of every version

The tools are in [`tools/`](tools/) and the text made for this patch is in [`translations/`](translations/). The patch is also listed on [romhacking.net](https://www.romhacking.net/translations/7714/).

## Credits

- **Sega:** the game, and the English text, voices and art from the PC version.
- **ongo_gablogian and the original translation team,** for the Adventure story and the first English menus, which is what first made the game playable in English.
- **Partyderp64,** whose `PPT3dsENG_0.3dx` build added English story voices to that translation. This patch started from it. Since then much of it has been replaced with Sega's own text, voices and art, or redone.
- **SRKTiberious,** for the English logo on the HOME menu, shape and picture, made in 2019 from Sega's artwork.
- **ok-andy,** who found what was wrong with the old logo, tracked down SRKTiberious's one, wrote the first version of the fix and tried it on a 3DS with 1.1.9.
- xdelta3 (Joshua MacDonald), 3dstool, ctrtool, Batch CIA 3DS Decryptor, Luma3DS and Azahar. Some of the tooling comes from my [TGAA 3DS patch](https://github.com/Akoi89/tgaa-3ds-english-patch).

The tooling was written with LLM assistance (Claude, through Claude Code). Most of the text and the voices come from Sega's PC version. Claude drafted about 400 lines for screens the PC version doesn't have, and Gemini reviewed them. Claude also worded many of the picture labels, which were redrawn with scripts. I directed the work and decided what went in.

If you want Sega's translation as Sega made it, buy *Puyo Puyo Tetris* on PC or a current console.

## License

The tools and documents here are GPL-3.0-or-later; see [LICENSE](LICENSE) and [NOTICE](NOTICE). That doesn't cover Sega's game content or the files carried over from the earlier fan translation, or SRKTiberious's logo.

*Puyo Puyo Tetris* is © Sega, and Tetris is a trademark of Tetris Holding. This is an unofficial fan patch and isn't affiliated with or endorsed by either.

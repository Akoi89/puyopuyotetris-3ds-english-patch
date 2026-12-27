# Puyo Puyo Tetris: 3DS English patch

**Sega's official English text and voices, from the Steam release of *Puyo Puyo Tetris*,
carried onto the Japanese Nintendo 3DS release, DLC included.**

*Puyo Puyo Tetris* (3DS, 2014) never had an English release. Sega localized the game for PC
and consoles in 2017 but never brought that text back to the handheld. ongo_gablogian's fan
translation carried the Adventure story across, and Partyderp64's `PPT3dsENG_0.3dx` build
added English story voices on top of it. Between them they still left the online menus, the
prologue, the error dialogs, the shop, most of the in-battle character voices, the DLC
chapters and every texture label in Japanese.

This finishes it: about 99% of displayed text, all 37 characters' in-battle voices, all
three DLC story chapters (text and voices), the online UI textures, and the DLC shop icons.
Sega's own English sprites are used wherever they exist in the Steam data rather than
anything redrawn by hand.

Nearly every count here is reproducible. The method is in [DETAILS.md](DETAILS.md), and
most of the tools that produce those counts are in [`tools/`](tools/), which ships as
source. The exceptions: the two string totals in DETAILS, 1,411 and 875, came from a count
made while the work was going on and no shipped tool reproduces them, so treat those two as
approximate; and the voice re-level tools used from 1.0.8 through 1.1.1 depend on local
analysis helpers that live in a private work repo, not in `tools/`, so don't expect to
rebuild that step yourself from what's published here. The same goes for the scripts
that staged and checked 1.1.2's and 1.1.3's redrawn pictures, which aren't in `tools/` either. Where
something has not been verified, TESTING.md says so.

**[Download the current build from Releases](../../releases/latest)** (build 1.1.9, DLC
0.3.4). What changed in each build is in [RELEASE_NOTES.md](RELEASE_NOTES.md). Also listed
on [romhacking.net](https://www.romhacking.net/translations/7714/).

> ### Playtesters wanted
>
> **It runs on a New 3DS, a New 3DS XL and an original 3DS.** On a console, people have booted it,
> played a few matches, played the story as far as stage 4-1 and played DLC Adventure stages. DLC 0.3.3
> installs and its EX chapter 10 plays.
>
> **I haven't heard back yet on these**, so a report on any of them helps:
>
> - 1.1.9, which is new: the units on the Adventure mission card, the wins line on the Stats screen, "Ready?" at the start of a
>   match, and the preview pictures on the Solo and Multiplayer Arcade tiles
> - 1.1.8 and DLC 0.3.4, which came out just before it: the English voices in EX chapter 9, the new story lines in EX chapters 8 to 10,
>   the lessons, and the pictures that were cleaned up (I've seen some of these in an emulator)
> - the story after stage 4-1, and EX chapters 8 and 9
> - the Japanese-voice DLC
> - the line breaks changed in 1.1.5, 1.1.6 and 1.1.7 (on a console, Tee's profile, the stage 3-4 bubble and
>   the Big Bang panel look right; I've seen some of the others in an emulator)
> - the pictures redrawn in 1.1.2, 1.1.3 and 1.1.4 (checked in an emulator or in the built files, not on a console)
> - the voices whose volume changed in 1.1.0 and 1.1.1
>
> **[Report anything wrong in issue #1](../../issues/1)** (which screen, and a photo beats a
> description). Don't check first to see whether I already know. A duplicate costs me
> nothing and a report you talked yourself out of costs me a bug.
>
> **[TESTING.md](TESTING.md) lists what's already known**, along with what to install and
> how to identify the build you're running.

> **You need the Japanese base game.** It isn't distributed here or anywhere in this
> project. Cartridge or your own dump.

---

## What you need

| | |
|---|---|
| Japanese *Puyo Puyo Tetris* (3DS) | your own copy |
| **Patched base game** | `PuyoPuyoTetris-Base-xdelta.zip` (xdelta3 patch for your own decrypted dump; patching is the only route to the English HOME menu banner), or built from your dump with `tools/build_cia.py`, or `PuyoPuyoTetris-LayeredFS.zip` on a Luma3DS card (copy the `luma` folder inside it to the root of the SD card) |
| The Japanese v1.2.0 update | code only; installs over the patched base safely |
| **The DLC** | `PuyoPuyoTetris-DLC-patched.cia`, or `PuyoPuyoTetris-DLC-xdelta.zip` for your own DLC dump, which produces the same file (the steps are in its readme). If an older DLC is installed, install this one over it. **Install it with FBI**; the ordinary Custom Install fails on it (see below). |
| **Japanese-voice edition** (optional) | the same English text with every voice left as Sega's Japanese: a zip with the base and DLC xdelta patches, a LayeredFS zip, and a DLC CIA, all at 1.1.9 / DLC 0.3.4 as of this build. Install one edition or the other, not both |

Install order is base, then Japanese update, then DLC. The title screen reads **ENG
1.1.9** on both editions. The HOME menu jingle, not the version stamp, is what tells the two
editions apart.

> **Install the DLC with FBI.** The ordinary Custom Install can't install this DLC and lists it as
> Failed. The file isn't damaged: it leaves out the empty placeholder parts of Sega's DLC, and Custom Install doesn't make all
> the folders that the remaining parts go in. Only the DLC is affected. If you prefer Custom Install,
> [version 2.1-fork4 of my fork](https://github.com/Akoi89/custom-install/releases/tag/v2.1-fork4)
> or later installs it.
>
> In the Azahar emulator (one version tried) this DLC doesn't work: installing it crashed Azahar, and with the files
> put in by hand the game stops when you switch to the EX chapters. The same missing empty parts are the likely cause, since
> Sega's full DLC is fine there.

> **If you're using any of the xdelta zips, dump the title as an encrypted CIA and do the rest
> on the PC.** In GodMode9, press HOME, choose Title manager and the SD card, press A on the title, then Manage Title... and
> **Build CIA (legit)**. Don't pick **Build CIA (standard)**: that one decrypts the file. If the English
> version is already installed, use the Japanese dump you made before; GodMode9 would dump the English one. Copy the CIA to your computer. For the base game, run Batch CIA 3DS Decryptor on it there; the .cci file it
> makes is what the base patch applies to. GodMode9's own decrypt hands you a file of the **right size** that isn't the
> same bytes, and the patch will refuse it with `target window checksum mismatch`, so a
> matching file size is not proof your file is right.
>
> **The DLC is different: don't run the decryptor on it.** Its patch uses `ctrtool.exe` from the decryptor's
> folder and a few commands, which are in the zip's readme. The patch in the 0.3.3 download and earlier
> couldn't work with the steps its readme gave, and that was my mistake. Don't use an old patch file with the new
> steps. An encrypted dump you already have is fine. `PuyoPuyoTetris-DLC-patched.cia` is the same DLC ready made,
> if you'd rather skip this.
>
> Each zip's readme has the SHA-256 of the file you should end up with, and for the DLC also of the joined file
> you check before patching. The LayeredFS zips need none of this.

The patched base game is a full copy of the game with English inside it and is **not
published**; the LayeredFS zip is the published form of the same files. An update-title CIA
was tried and withdrawn, because this game's code only ever opens the base RomFS (details
in TESTING.md).

In both editions, the electronic manual you open from the HOME menu is still in Japanese. What else
stays Japanese, and why, is in [TESTING.md](TESTING.md).

### Checking a download

These are the current files on the v1.0.0 tag; the tag's files are replaced in place with each build, so an older download will not match.

| File | Bytes | SHA-256 |
|---|---|---|
| `PuyoPuyoTetris-Base-xdelta.zip` | 169,059,189 | `e5cfabf7d871bd0f278d0facade9ba2d7e913f1da663ffe443ba0ec8591540fe` |
| `PuyoPuyoTetris-DLC-JP-voices-0.3.4.cia` | 102,921,088 | `142747ea70f74a5b46b188b18394a6555ec8f079bd4f704d9d32442f54b54836` |
| `PuyoPuyoTetris-DLC-patched.cia` | 98,583,424 | `95ff9533b938d7bd6f770cd82d431abab297a6265340042b7b7b9d57d2576634` |
| `PuyoPuyoTetris-DLC-xdelta.zip` | 33,998,520 | `2b7f5b9a453cf96c8e14da289addfe0d975fa23e520719f937bfef09b8676886` |
| `PuyoPuyoTetris-JP-voices-LayeredFS.zip` | 21,819,088 | `a55e86d6d228ab14a76e7558a4f400f04d289036d1ff434cc5ac497167eaaf4b` |
| `PuyoPuyoTetris-JP-voices-xdelta-patches-1.1.9.zip` | 11,641,931 | `9657abc999c37dc7b945d76e5ecaacfc3ff022abb9b27fd080efc065ed980232` |
| `PuyoPuyoTetris-LayeredFS.zip` | 184,388,718 | `b1aa7a4651cbe8b1604387a982bc88bbce237a2d79d2777d51035f7eddcb30ef` |
| `PuyoPuyoTetris-xdelta-patches-1.1.9.zip` | 202,904,954 | `e9e970b1cc37d31db02d4d98040e1a9582cb68ecf78913abffbf74f490512b2d` |

LayeredFS zips from before 28 October 2026 were missing about 120 files (the character name plates, the save and replay screens and a lot of text), so a game running from them showed a mix of English and Japanese. If you used one before that date, download it again.

## How it works

`tools/` holds everything, GPL-3.0-or-later, and `translations/` holds the hand-written
English (`tr_batch*.json`, `tr_extra.json`, `labels_en_p*.json`). Fix a line there and
rebuild. What each tool does is in [DETAILS.md](DETAILS.md).

For the optional English HOME Menu logo correction, see the
[banner geometry fix guide](tools/banner_geometry.md). Apply the English base-game patch
first, then run the banner fix on the resulting decrypted base CIA. LayeredFS alone
cannot change the HOME Menu banner.

The tooling was written with LLM assistance (Claude, through Claude Code). Nothing
generated ships in the patch: the text and voices are Sega's own files out of the Steam
release, apart from the 392 lines written by hand for screens that don't exist on PC, and
the tools ship as source so you can check that, except the voice re-level tools noted above.

## Credits

Sega for the text and voices.

**ongo_gablogian and the original translation team** for the Adventure story and the UI
texture work, which is what made the game playable in English at all.

**Partyderp64**, whose `PPT3dsENG_0.3dx` build put English story voices over that
translation. That build is the one this patch started from. Since then much of its text has been
replaced with Sega's official English, over a hundred of its pictures have been redrawn, and the 13
battle voice banks it had already made English were re-imported at Sega's own sample rate.

Tooling reused from the
[TGAA 3DS patch](https://github.com/Akoi89/tgaa-3ds-english-patch) (3dstool, ctrtool, the
CIA and NCCH writers).

If you want Sega's translation properly, buy *Puyo Puyo Tetris* on PC or a current console.

## License

The tools and docs in this repository are GPL-3.0-or-later; see [LICENSE](LICENSE) and [NOTICE](NOTICE). Sega's game content and the fan team's own files carried through from earlier patches are not covered by that license.

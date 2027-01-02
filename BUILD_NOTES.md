# Build notes

This is the full technical record of every build. RELEASE_NOTES.md is now
written for players and kept short; everything that used to live there,
including every figure and measurement, stays here in full.

The completed English patch. This release tag is v1.0.0; each build so far has replaced the assets on it, and the current one is **1.1.10** with DLC 0.3.4 (see below). **Booted on a New 3DS** on 6 September 2026 (install, HOME Menu, title and main menu; 1.0.11 fixes the misaligned error dialogs that run found; 1.0.12 changes eight textures and was checked in Azahar; 1.0.13 fixes the EX chapter line breaks and the Party-mode Time Up graphic; 1.0.14 raises two base-game speech bubbles; 1.0.15 re-breaks the base-game Adventure dialogue so no line runs past the bubble edge; 1.1.0 re-levels quiet battle and DLC voices and re-imports the base game's story voices; 1.1.1 puts Sega's text on lines that still carried the earlier fan translation's wording, re-levels the story voices a second time, and adds Steam's art for the mission "New!" tag, the Broadcast Station screens and the DLC shop; 1.1.3 redraws the Tetris combo bar, the replay hint strip and the school gate sign; 1.1.2 redraws 111 pictures from Sega's original Japanese art and has been checked on an emulator only (Azahar, English-voice edition; see the 1.1.2 section below); 1.1.1 was booted in Azahar on 28 September 2026 with the DLC installed, where the title screen, the DLC stage's new shop sign, and the mission screen's "New!" tag and opening story text all showed correctly, but the re-levelled voices, the Broadcast Station art, the Japanese-voice edition and a real console are not yet confirmed). DLC 0.3.3 trims the DLC to the 57 contents that carry anything and re-breaks 27 lines in EX chapters 8 to 10; the 0.3.3 files hadn't been booted at release, and a player has since installed them and played EX chapter 10 (see the DLC 0.3.3 section). Every file is verified byte-for-byte; base and DLC were tested in Azahar. See TESTING.md and the [testing record](#testing-record) at the end of this page, and report problems in [issue #1](../../issues/1).

- **Base game** (~99% of displayed text, all 37 in-battle voice banks (24 standard and 13 alternate), the online UI textures, the HOME Menu banner): build it from your own dump with `tools/build_cia.py`, or use **`PuyoPuyoTetris-LayeredFS.zip`** on Luma3DS. Title screen reads **ENG 1.1.10**; the built CIA reports 1.1.10.
- **`PuyoPuyoTetris-DLC-patched.cia`**: three story chapters, text and voices (763 of 763 clips as of 0.3.4), 33 shop icons and the three EX chapter plates, plus the DLC stage's shop sign and stage icon (0.2.10) and six redrawn chapter title strip pictures (0.2.11), then trimmed to the 57 contents that carry anything, with a smaller Suzuran Jr. High 4 name and 27 re-broken EX chapter lines (0.3.3). 0.3.4 is 98,583,424 bytes. TMD 0.3.4.
- **`PuyoPuyoTetris-Base-xdelta.zip`**: the base game as an xdelta3 patch (168,813,661 bytes) for your own DECRYPTED dump (Batch CIA 3DS Decryptor turns a base game dump into a decrypted .cci; that .cci is the source). Dump the title in GodMode9 with "Build CIA (legit)" and decrypt it on the PC; GodMode9's own decrypt gives a file of the right size that the patch refuses. It builds the full English CIA including the English HOME Menu banner, which LayeredFS cannot change. The README inside has the hashes and the command.
- **`PuyoPuyoTetris-DLC-xdelta.zip`**: the same DLC as an xdelta3 patch for people who would rather build it from their own dump. From 0.3.4 it starts from your encrypted dump: `ctrtool.exe` takes the parts out, they're joined into one file, and the patch applies to that. The README inside has the steps and the hashes. The result is byte for byte the released DLC CIA.
- Install order: Japanese base, patched base (or LayeredFS), Japanese v1.2.0 update (code only), this DLC.
- **Japanese-voice edition** (added 11 September 2026, asked for in [issue #2](../../issues/2)): the same English text and textures with every voice left as Sega's Japanese. A zip with the base and DLC xdelta patches, a LayeredFS zip and a DLC CIA. Same title ID as the English-voice build; from 1.1.1 it carries the same ENG stamp as the English-voice build (**ENG 1.1.10** now), since 1.1.1's, 1.1.2's and 1.1.3's fixes are text and art, not voice files, and this edition is rebuilt for them. Install one edition or the other, not both. Details in the section below.

**Withdrawn the same day: an "update title" CIA.** It packaged the English data inside Sega's v1.2.0 update. Puyo Puyo Tetris's code only ever opens the base game's RomFS (path type 0) and never asks for an update RomFS (type 5), so the console and Azahar keep reading Sega's Japanese files no matter what the update carries. It did nothing. If you downloaded it, delete it and install the official update instead.

The Japanese base game is not distributed here. 1.0.1 folded in a second-opinion review of the text made for this patch; 1.1.10 with DLC 0.3.4 (below) is the current build.

---

## 1.1.10

Both editions, base only. The DLC stays at 0.3.4. Two files differ from 1.1.9: the HOME Menu banner in the ExeFS, and the title picture with the version
stamp. The program itself is unchanged. The base patch needs redoing.

From 1.0.10 to 1.1.9 the banner was Sega's own 3D model with the English lettering drawn into its texture. The model's outline follows the Japanese
letters, so the English ones sat on a white cloud of the wrong shape. ok-andy reported it in [pull request 3](../../pull/3), found an English model and picture that SRKTiberious
had [posted in May 2019](https://gbatemp.net/threads/wip-puyo-puyo-tetris-3ds-eng-translation-v0-3dx.536876/post-8636707), and offered a tool that puts it into the American and European English slots.

1.1.10 uses the same model and picture in all 12 region slots, in both voice editions. To make that fit in the space the ExeFS has, the texture is
stored as RGB565, the format Sega uses, and points that were stored more than once are merged (4,578 down to 1,558). Every triangle keeps
its position and its place on the picture. Back faces are hidden, as in Sega's model. The rest of the banner and each edition's sound are byte for byte the
ones from 1.1.9. `tools/banner_logo.py` does this.

In Azahar with a US HOME Menu both editions show the logo and start. The English-voice one is also installed on my original 3DS, and the
logo looks right on its HOME Menu.

The readmes in the zips used to say that nothing generated ships in the patch. That was wrong, and they now say the same as the README.

## 1.1.9

Both editions, base only. The DLC stays at 0.3.4 and the program file (ExeFS) is unchanged. The base patch needs redoing.

The program itself writes the star goals on the Adventure mission card and the top line of the Stats screen, with
Japanese characters in them. The English fonts didn't have those characters, and the game draws a missing one as
nothing. setup_F1 now has the seven characters the goals use, and their pictures read "pts" and "Level" between them;
the three that mean "or more" and "within" are blank on purpose. Time goals read right before and still do. mydata_F0
has the two from the Stats line, drawn as "Wins" and "Played", which are Sega's own words for them. "Ready?" (puyo2P) and "Game Type" and "Win Condition" on the Adventure map (adv_menue) use Sega's lettering from the PC
release, with the layout adjusted to fit. adv_popup says "Act 2" instead of "Chapter 2". "to Clear" on Tetris mission targets
(toko) lost a stray mark at its left edge.

Four textures were redrawn in English: the preview pictures of the Solo Arcade tiles (hitoride05), the Challenge tiles
(tokoton05_s) and the Multiplayer Arcade tiles (minnade05_s), and the "this league's results" heading on one Puzzle League results
screen (result_04a), which now has Sega's own "You" and "League Results" lettering from the PC release. That makes ten
files. The eleventh is the title picture with the version stamp, and no other game file differs from 1.1.8.

Both editions start in Azahar. In the English-voice one I looked at the mission card, the Stats line, "Ready?", the map
labels and the Solo Arcade and Challenge previews. I haven't seen the "Act 2" pop-up, "to Clear", the Multiplayer Arcade
menu itself or the Puzzle League heading. The [testing record](#testing-record) has the details.

On 27 December 2026 I installed 1.1.9 (English voices) and DLC 0.3.4 on my original 3DS, and the game runs. I haven't gone
through every changed screen there.

## 1.1.8 / DLC 0.3.4

Both editions, base and DLC. The program file (ExeFS) is unchanged.

**DLC voices (English-voice edition).** 20 clips in two EX chapter 9 scenes held the neighbouring line's recording, so
the voice ran one line behind the text. Three more clips (chapter 8 scene 5, chapter 9 scenes 4 and 7) were still
Japanese. Earlier notes said those three were re-recorded for the 3DS and have no English take; that was wrong, Sega's
PC files have all three. All 763 clips were matched by waveform against the PC recording that belongs to the line, and
all 763 agree now.

**DLC text.** 53 story lines in EX chapters 8 to 10: 29 showed only dots or marks, 17 carried another scene's line, 7
were reworded. They have Sega's own wording. One stage title typo.

**Base text.** Lesson lines that ran past their box are re-broken; lesson typos and wrong instructions, some hints, the
Online Shop placeholder and a league warning are corrected.

**Pictures.** 57 base pictures, of which about 50 can be seen in the game, and 33 DLC shop icons.

**Club greetings.** 129 speech bubbles (258 files: each bubble and its thumbnail) in English; 128 of them were Japanese.

**The DLC patch source.** The DLC xdelta files up to 0.3.3 were made against a copy of Sega's DLC with the CIA layer of
encryption removed and the NCCH layer left on. Batch CIA 3DS Decryptor, which their readme told people to use, removes both, and
with 701 parts it doesn't finish a DLC CIA at all. So following the steps never gave the right source. (A tool that
removes only the CIA layer would have.) From
0.3.4 the source is the 701 parts that `ctrtool --contents` takes out of the encrypted dump, joined in name order:
115,277,824 bytes, SHA-256 `54c770a5219f513500c7565b4fa277d39e0a9294899949d3c3a6d78937bf2af8`. It holds nothing
console-specific. The readme's steps were run as written on a dump with the ticket's console-specific bytes changed, for
both editions, and gave the released CIAs.

**The base patch.** Checked on a fresh Batch CIA 3DS Decryptor run, on two copies with changed card seed bytes and on one
with the whole header randomised, both editions.

## LayeredFS zips re-uploaded, 28 October 2026

A forum report (Japanese New 2DS XL, LayeredFS zip) showed scattered letters in the Online box, the VS name plates still
Japanese and an empty save box. Cause: both LayeredFS zips were built from the files this project had overridden, not from
everything the built romfs changes, so they left out files the CIAs carry. Measured by walking the English file tree the
CIAs are built from, skipping sound/: 99 changed files were in the English zip and 120 were not (58 text files, 30 character
name plates, the save, replay and dialog archives and a set of menus). Several of the missing text files are font-variant
files, so a game running from the zip drew English strings with the Japanese font file and only a few letters showed.
The same gap was noted at 1.1.2 and not fixed. The CIA and xdelta routes were never affected.

The rebuilt zips keep every earlier entry byte for byte and add every file of the built romfs that differs from the Japanese
original: the English zip goes from 2,465 to 2,586 entries (172,832,866 to 182,613,184 bytes), the Japanese-voice zip from
144 to 264 (10,283,834 to 20,043,525 bytes). The romfs they were built from is byte-equal to the romfs inside the shipped
1.1.3 CIAs (both editions). Laid over the Japanese original, the English zip reproduces the built romfs for all 3,911 files;
the Japanese-voice zip reproduces 3,910, the exception being one story stream (`sound/stream/MZV_07_01_1_039.dspadpcm.bcstm`)
that is absent from the Japanese original and that this edition's zip has never carried. Each zip's README says what changed.
The build is still 1.1.3. Neither rebuilt zip has been run on a console or in an emulator.

## DLC 0.3.3

The DLC file is smaller and starts much faster, and 27 text lines in EX chapters 8 to 10 break in new places so they
fit. The base game is unchanged from 1.1.3 (the title screen still reads ENG 1.1.3), and both editions get all of it.
DLC 0.2.12, which carried the Suzuran plate fix below, was built but never published on its own; it is folded into
0.3.3, so the last published DLC before this one is 0.2.11.

**Trimmed from 701 contents to 57.** Sega's DLC has 701 content slots. Only 57 carry anything. The other 644 are one
identical 20,480-byte wrapper each (13,189,120 bytes together, 11.4% of the file), and each holds a single 1-byte file
called `dlc_dummy.dat`. The 57 that stay, by content index in hex: 0000 (the content list and 44 item icons); 0010 to
0012 (the three EX chapters, 8, 9 and 10, with their voice streams: 252, 252 and 319 files); 0065 to 0070 (12 music
banks); 00c9 to 00cd (stage backgrounds); 012d to 0138 (12 alternate battle voice banks, still Sega's Japanese
recordings in both editions); 0190 to 0195, 019b and 01c3 (Puyo
skins); 01f4 to 01f9, 01fe and 01ff (Tetrimino skins); 0259 to 0260 (8 greeting packs, each a 1-byte file). Every kept
content keeps its id and its index, nothing is renumbered, and the CIA header's content-index bitmap has exactly
those 57 bits. Sizes, 0.2.12 to 0.3.3: English-voice 111,860,800 to 98,640,768 bytes, Japanese-voice 116,141,120 to
102,921,088 (the published 0.2.11 files were 111,885,376 and 116,165,696). The TMD version is 0.3.3 (value 51), above
the 0.3.2 test build (50). Nothing is removed from the game: no art, voice, music or script is lost, only the empty
slots.

**Start times.** One console (a tester's, issue #1, 21 and 22 October 2026): no DLC installed 6.74 s, Sega's own
untouched DLC 91.9 s (1 min 32 s), the trimmed 57-content build 11.84 s. That works out to about 0.1 s per content
slot (about 0.12 s per slot over the 701, about 0.09 s per slot over the 57), whatever the slot's size.

**Hardware test build.** A test build with the same 57 contents (version 0.3.2, built from 0.2.12 with the Suzuran
fix) was installed and played through on that console on 22 October 2026: all DLC skins, stages and EX chapter 8, no
crashes. The independent review also compared the Japanese-voice 0.3.3 ticket and TMD with that test build's and found
them identical apart from the versions and the hashes of contents 0010 to 0012.

**The Suzuran plate.** In 0.2.11 the selected "Suzuran Jr. High 4" stage name overran its plate (the reporter's
screenshot). The name is now drawn a little smaller. That change came in with 0.2.12 and is part of the test build too;
I have no report on whether it now sits inside the plate.

**27 text re-breaks** in five tables: adv_menu08 (2 conditions), adv_menu09 (3 conditions), vs_adv_08 (4 result
quotes), vs_adv_09 (8) and vs_adv_10 (10), so 22 result quotes and 5 level-select clear conditions. Only the break
position moved: a line break replaces a space, the words of every string are identical to before (asserted string by
string), section and entry counts match 0.2.12's, and each of the five tables is the same byte size as before. Limits
used: result quotes 255 px and at most 3 lines; level-select conditions 185 px and at most 2 lines (the chapter 8-9
condition at 198 px spilled past its box in the reporter's capture). Widths come from a width model through the Latin
atlas, calibrated on the reporter's captures of 8-6, 8-7 and 8-9 to within a few pixels. Before, the widest quote
line was 376 px (vs_adv_10 entry 9); after, the widest re-broken quote line is 227 px and the widest condition line
149 px. Examples: "The more Puyos you pop at one time," / "the more points you rack up!" (279 and 216 px) now
reads over three lines at 121, 154 and 216 px; "Score 50,000 pts before reaching" / "Level 10!" (197 and 52 px) now
reads "Score 50,000 pts before" / "reaching Level 10!" (144 and 105 px). No quote or condition has had a word added or
removed.

**One quote needs four lines.** vs_adv_09 entry 3 (the Back-to-Back Tetris hint) does not fit in three lines under
the limit, so it is set in four (163, 198, 219 and 226 px). No result quote in the game has used four lines before,
and where the fourth line lands has not been seen.

**The 255 px limit is soft.** The calibration records I have disagree about where a result quote clips: somewhere
between 251 and 277 px. The 27 re-broken lines are at most 227 px, so they are safe either way. About ten unchanged
quotes at 250 to 255 px might sit at the edge: vs_adv_09 entries 0, 2, 4, 8, 14 and 19; vs_adv_08 entries 3 and 17;
vs_adv_10 entries 11 and 15. I left them alone.

**Read-back.** Both CIAs were read back with a separate parser, not the build's own: 81 checks, 0 failures. They cover
size and hash, the TMD content count (57, against 701 before), version fields, 57 unique ascending ids with id equal to
index, every chunk hash, the info record and top hash, the TMD size field, the CIA header bitmap, certificates
identical, the ticket identical except its version, the file lists of contents 0010, 0011 and 0012 (252, 252 and 319
files), that exactly the five text tables differ from 0.2.12 (the other 250, 250 and 318 files are byte-identical),
the section and entry counts, and that the two editions carry identical text. An independent review re-measured all 27
strings and accepted the build.

**Failure classes.** (A) Nothing grows: the three changed contents are exactly the byte size they had in 0.2.12
(English-voice 11,403,264 / 9,367,552 / 13,099,008), and the largest kept content equals the largest in 0.2.12, which
ran on a console as 0.2.11 and as the test build. (B) No index shifts, as above; I could not prove that no game code
tests an empty slot by index, and the test build ran without that surfacing. (C) No new control codes; only the
position of an existing line break moved. (D) The three contents were rebuilt with the same file-system tool as every
earlier DLC build, and the TMD records and hashes were recomputed. (E) See the patches below. (F, H) Hardware and
saves: see the next two paragraphs.

**The ticket still licenses 1,024 indices.** The ticket's content-index table is unchanged from Sega's: one bitmap
block licensing all 1,024 indices, while the TMD lists 57. The hardware-tested 0.3.2 test build had exactly the same
property and installed and ran, so this adds no new risk, but no test has isolated it.

**Installing over an older DLC, and saves.** Whether installing this over an older 701-content DLC, and a save made
with the full DLC, load cleanly was not isolated by the one hardware test. The tester's report (the unlocks showed,
skins and stages were usable, EX chapter 8 played) is the only evidence, and it does not say whether the save predated
the install. Nothing a save stores is changed by the text edit.

**Patches.** The two DLC xdelta patches (English-voice 33,886,347 bytes, Japanese-voice 2,558,230 bytes) were built
with `-a -A` against a source whose whole header region (CIA header, certificates, ticket, TMD) is scrambled, so they
carry neither the source's hash nor a local path. Each reproduced the target hash from the real source, from two
copies with perturbed ticket bytes and from one copy with the whole header randomised. The three rebuilt zips (the
DLC zip, 33,897,980 bytes, and the two patch bundles, 202,264,368 and 10,964,740 bytes) were extracted and applied
with their own xdelta3.exe, and every output matched. A fresh Batch CIA 3DS Decryptor run on the encrypted DLC dump
decrypted all 701 contents but produced no output file in my environment, so the "fresh decrypt" case rests on the
decryptor output used for the build (it differs from the encrypted dump only in ticket bytes and the CIA-layer
decrypt) plus the whole-header-randomised copy, which covers every byte the decryptor varies.

**Correction, 1.1.8:** that was wrong. See "The DLC patch source" under 1.1.8 / DLC 0.3.4.

**Not verified.** The 0.3.3 CIAs have not been installed or booted anywhere, in either edition; the only hardware
evidence is the 0.3.2 test build with the same 57 contents. The 27 re-broken lines have not been seen in the game.
The four-line quote, the unchanged quotes near the width limit, the Suzuran plate, installing over an older DLC and
the ticket's 1,024 indices are all as described above.

## 1.1.3 / DLC 0.2.11

A pictures-only build for the base game; the DLC is unchanged. Three Japanese leftovers were redrawn: the Tetris
combo bar and the notice beside it, the replay speed hint strip, and the sign on the Magic School gate pillars. Six
textures in five archives changed, in both editions. Text, voices and the program file are the same as 1.1.2; the
only other file that changes is the title screen stamp, now **ENG 1.1.3**.

**What changed.**
- `tetris/tetris2p/tetris2p.narc`, member 7 (RGBA4): the combo bar reads "COMBO" where it said "REN" (the bar keeps
  the 3DS version's navy colour, since every label on that side is navy; Sega's PC bar is grey), and the notice
  that shows a chain of line clears reads "CHAIN!" and "LINES" where it had Japanese text and "LINE". The engine
  draws these through fixed cells in the archive's layout data, so the lettering stays inside the original cells.
- The Magic School gate: the Japanese "pu" character on both pillars is a Latin P in three textures,
  `ingame_bg/bg_0030.narc` and `adventure_bg/bg_0030.narc` (ETC1A4, the sign is part of the brick picture, so the
  surrounding brick was rebuilt with inpainting) and `ingame_bg/s_bg_0030.narc` (the small school scene). The credits
  scene shows the gate too; which of the three pictures it draws was not pinned down, and all three are fixed.
- `tenp/replay/replay.narc`: the replay speed hint strip reads "Press left/right to adjust playback speed!". That
  is Sega's own wording; it is in the Steam data as `tenp/replay/replay_e` and an earlier note in this file saying
  the strip was not found anywhere was wrong.
- `title/title.narc`: the stamp.

**How it was checked.** Both built CIAs were read back independently: the title version, contents 1 and 2, the program
file and ExeFS identical to 1.1.2, the file system hash, and the file system compared with 1.1.2's, which differs in
exactly six files (the five archives and title.narc) in each edition. Each replaced texture was decoded back out of the CIA and compared with its
source picture: exact for the RGBA4 and compressed ones, and for the two ETC1A4 ones identical to the encoder's own
preview with every pixel outside the block-aligned box unchanged from 1.1.2 (46 of 46 checks pass). ETC1A4 re-encodes
whole 4x4 blocks, so pixels inside the edge blocks of the redrawn area can move slightly: at most 21 levels in the
brick pillar blocks of the battle picture and one visible pixel (10 levels) in the adventure picture. The two
compressed pictures got smaller than the shipped ones at the same decompressed size. The xdelta patches were built
and proven as in 1.1.2.

**Checked in a game.** In Azahar (English-voice edition only): the title stamp reads ENG 1.1.3, and the credits scene
shows a Latin letter on both gate pillars (at that size it reads a little like a lowercase p). Not seen: the combo bar
and the CHAIN!/LINES notice (they only show in a Tetris match that reaches a combo), the replay strip (needs a saved
replay), the gate in the battle and small-scene pictures (no Versus stage uses it) and the adventure cutscenes, and
nothing has been run on a console.

LayeredFS: the five archives are new files in the zips (they were untouched Japanese originals in 1.1.2's), so the
zips grow by those and the new title.narc.

## 1.1.2 / DLC 0.2.11

A pictures-only build. The earlier English lettering on a set of menu, Club, internet,
replay and results pictures, two main menu tile previews, the "Ready" call, the tournament
card, a banner and the DLC chapter title strips had problems, so 111 pictures were redrawn
from Sega's original Japanese art, 105 in the base game and 6 in the DLC. Text, voices and the program file are the same as 1.1.1 / DLC
0.2.10; the only other file that changes is the title screen stamp, now **ENG 1.1.2**.

**What was wrong and what changed.** Plates, pills and icons that an earlier pass had erased
are back. The lettering now follows the original's outline, shading and size instead of plain
thin text, and text in grids is one consistent size. Japanese leftovers on a few screens are
English now. Some textures looked slightly washed out or see-through, from a 4-bit colour
rounding that came in with the earlier fan translation; they are exact again. Wording the
player may notice: the wins counter (was "beaten"), "Chain FX" for the Chain Animations
option, "chains+" and "colors+" in a rule tip, "RANK" on the club rank pill, "Interstellar
Dream" (was "An Interstellar Dream") on a DLC chapter strip, the tournament card's "Wins" /
"High Score:" / "Final Score:" (were "beaten" / "Best Record" / "This Run"), and "Big Bang
Mode" (was "Bing Bang Mode"). The main menu's Online tile preview now reads "Must Watch!" and
"Choose a replay", the My Data Options tile preview shows "Tokyo" for Location (it was a
Japanese prefecture), and the "Ready" call (picture 73) was redrawn after the first emulator
pass showed it clipped; the second pass shows it whole.

**Counts, from `_img112\MANIFEST.json`.** 39 archives are touched (33 base, 6 DLC) and 111
entries are replaced (105 base, 6 DLC); none were blocked. By format: 95 RGBA4, 7 ETC1A4,
8 RGBA8 and 1 RGBA5551. The overlay is 58,850,507 bytes. 12 archives change size; of
those, four grew (system 61,799 to 65,645 bytes, bottom_bg 157,507 to 175,379, party2p
230,080 to 239,118, toko 616,124 to 622,123). The two newest overlay files are the main
menu's and My Data's tile-preview archives (menu\main_menu.narc and mydata\mydata\mydata.narc,
both taken from the earlier fan translation's tree, same size as before, spliced in place). In the DLC, the six pictures sit in contents
0010, 0011 and 0012 (two archives each); content 00ca and every other content are
byte-identical to 0.2.10.

**Checks that were run.** Each of the 111 replaced entries was decoded back out of the
patched archives and matched its source image (RGBA exact; ETC1A4 alpha exact with a
maximum colour error of 0 on visible pixels), 221 untouched members and 490 untouched
texture entries in the touched archives were byte-identical to 1.1.1, and the same decode
was repeated on the built CIAs for both editions (105 base and 6 DLC pictures each, 0
mismatches; 160 checks passed, 0 failed). The title stamp was read back out of the built base CIAs as an image. The
earlier 1.1.1 art in the same archives (the "New!" tag, the Broadcast Station badges) is
untouched except one overlap: the "New!" tag's texture entry is redrawn again, and of the
1,043 pixels 1.1.1 had changed in it, the new version matches 1.1.1 on all 780 visible ones.

**Checked on an emulator only.** Azahar on a PC, English-voice edition only, saves untouched. Pass 1 (an
earlier 1.1.2 build): title stamp "ENG 1.1.2", Quick Play and all main menu tiles, Options (Chain
FX, SpotPass Toggle, Location as a spinner), Solo Arcade tiles, Versus setup, rules panel and Handicap,
pause menus, My Data (Stats, Theatre, Options, Shop), Adventure mission panel "Your Mission:" and the "New!"
tag. Pass 2 (this final build, viewed at 2x): the "Ready" call whole in Endless Puyo, Endless Fever, Marathon,
Sprint, Tiny Puyo and Ultra (letters shrink toward the end, as in the Japanese original); the Online tile
preview ("Must Watch!", "Choose a replay"); the My Data Options tile preview (Location "Tokyo"); the Endless
Puyo Puyo mode card; no crash, freeze or garbling. Pass 2 was cut short by a usage limit before the versus
"Ready" burst, so "Ready" was not checked in a versus match. Not seen: a real console, the Japanese-voice
edition booted, the DLC chapter title strips in game, the tournament card (Wins / High Score: / Final Score:)
on a live screen. Captures: work\_rig112b. Not run on a real console.

**Known problems added.** A few labels are wider than the box the original art had for them
and some of the small grids use condensed lettering to fit; four small rank-suffix pictures
(the Japanese mark that follows a rank number) on two replay and league screens are still
Japanese; and the right-hand column on the tournament screens is text the game builds itself
and may read oddly; and eleven other untouched pictures still show Japanese (work\_leftover112\CANDIDATES.md items 1 to 11; item 12 is the logo, a brand mark, left alone): the six tile previews in menu\nettop.narc (nettop08), the Solo Arcade tile pictures tokoton05_s, hitoride05 and minnade05_s (HUD labels), the two rule-settings pictures gamesetting01 and gamesetting02 in ingame_common.narc (use on screen unconfirmed), clubentry02 (vertical club sign-up label), the replay speed hint strip in replay.narc, result_04a (the "this league's results" text, top right), and standby_puzzleleague05 (faint laurel emblems) and standby_puzzleleague00 (a dark emblem, text not legible, not verified). tokoton05_s, hitoride05, minnade05_s and result_04a were redrawn in 1.1.9.

**Both editions.** The Japanese-voice edition is rebuilt with the same picture overlay and
stays at the same version number as the English-voice build: **ENG 1.1.2 / DLC 0.2.11**.

## 1.1.1 / DLC 0.2.10

The final check of 1.1.0 (in-game, both offline and on the rig) found that a real share of the
base game's text was still the earlier fan translation's own wording rather than Sega's,
typos and wrong numbers included, and turned up new art and voice leftovers besides. This
build fixes what the check found.

**Text.** `inject.py` had started from the fan translation's own romfs and only pulled Sega's
Steam text in for lines the fan build had left in Japanese; lines the fan had already
translated passed through untouched. That was never a documented choice; BUILD_NOTES only
ever said the base text came from the fan translation. An audit found 367 lines across 38
base text tables where this had left the earlier fan wording standing where Sega's own line
existed, worst in the Adventure story (chapter01 and the shared script) and the lesson
screens; examples include Adventure mission targets missing a zero ("Score 10,00 pts" for
10,000), "This it not good!", "spayed", "Let met check", "focuse", "frightened.!", and "that
this". Seven rows were kept as shipped after review: six lesson lines about pressing the A
or B Button, which are already worded for the 3DS control scheme where Steam's own two
button-name variants are its own PC phrasing, and one placeholder-only slot with no real
fan line behind it. The other 365 rows take Sega's text, rewrapped for the 3DS bubble the
same way as 1.0.15's line-break fix; 2 bubbles grow a line taller to hold the result. Control
codes, the font's glyph coverage (including Sega's ASCII "~" in place of the fan build's
fullwidth "～"), and the word order of every rewritten line were checked before release.
The DLC's text was Sega's own from the start and needed no change here. Booted
in Azahar on 28 September 2026: the opening story scene played with the new
text, the first line confirmed against the game data and the screen captures
showing the lines after it; the rest of the 367 rewritten lines have not been
seen running yet.

**Story (Adventure) voices, re-levelled a second time.** 1.1.0's rule brought every story
stream up toward the Japanese line's loudness and, on a few of the loudest lines, ended up
sounding squashed. This build's rule instead brings any line louder than the Japanese take
down to it, and raises a quiet line toward the Japanese level only as far as a per-line
limiting cap allows, so nothing gets pushed past clean; where even that isn't enough on a
handful of lines, the gentlest clean level under today's loudness is kept instead of forcing
a match. Of the 2,320 story streams, 1,145 files changed from the 1.1.0 bytes and 1,175 stayed
byte-identical to it; raised lines land at or within 0.1 LU above the Japanese level, and no
stream has a clipped run of samples.

**Art from Steam's PC release**, matched to the 3DS screens the same way as 1.0.7's sweep:
the Adventure mission screen's red "New!" tag (the Japanese screen had a "新ルール" banner
in its place); the Broadcast Station's eleven replay badges, which needed
fixing on both screens that carry them; and the DLC stage's shop sign and its stage-select
icon, both of which read "Ando Family FRESH PRODUCE" in Sega's own lettering. Each was
checked against a render before building. Booted in Azahar on 28 September 2026: the mission
screen's "New!" tag showed correctly on the Your Mission screen for Act 1 stage 1-1, and both
the DLC stage's preview and its in-match background showed the new shop sign with no gaps
around it. The Broadcast Station screens are online-only and not reachable offline, so their
badges are still checked only as rendered images, not confirmed running.

**Known problems added.** A faint Puzzle League medal crest is listed as known rather than
fixed: Sega's own English version of it was tried and read worse once fitted into this
game's smaller crest, so the Japanese one is kept. The Slot rule's "N more Puyo" counter and
a handful of baked-in online menu preview cards are also newly listed as known; neither has
a usable English source anywhere in Sega's PC release. Separately, the Tetris-side HOLD/NEXT
labels looking clipped, already reported and listed as known in issue #1 since 1.0.6, is now
also listed in TESTING.md and RELEASE_NOTES.md, which had not carried it.

**Docs.** README.md no longer implies every tool that produces this project's counts ships
as source: the voice re-level tools used since 1.0.8, including this build's, depend on
local analysis helpers that live in a private work repo, and DETAILS.md says so plainly
instead of naming scripts that aren't in `tools/`. The zip readmes' known-problem list now
carries the stylised online-menu mode names alongside everything else.

**The Japanese-voice edition is rebuilt for this release**, the first time since 1.0.15 that
it moves with the English-voice build's version number: none of the above touches a voice
file, so the same text and art overlay applies to both editions, and both now read **ENG
1.1.1 / DLC 0.2.10**. Its own rebuild recipe (swap the `sound` folder for Sega's Japanese
one, compare file by file) is unchanged; see the section below.

What has been checked so far: every rewritten table was verified byte for byte against its
source list, control codes preserved, box widths checked against each scene's own font, and
the story-voice set was re-verified byte for byte on the way into both CIAs; a second reviewer
checked the rework independently. **Also checked**: booted in Azahar on 28 September 2026
with the DLC installed (every content read back equal to the CIAs); the title screen read
ENG 1.1.1, the DLC stage's shop sign and stage-select icon showed the new art with no gaps,
the Adventure mission screen's "New!" tag showed on Act 1 stage 1-1, and the opening story
scene played with the new text (the first line confirmed against the game data, the screen
captures showing the lines after it). **Not yet checked**: the re-levelled story voices and
the Broadcast Station badges (online-only, so far checked only as rendered images), the
Japanese-voice edition (same files verified byte for byte identical, but not run), and a real
console.

## Japanese-voice edition (first released 11 September 2026 for 1.0.12, now 1.1.10 / DLC 0.3.4)

Asked for in issue #2: the English text without the English voices. This is
the 1.0.12 build taken apart and put back together with its `sound` folder
swapped for Sega's original (2,320 story voice streams and the in-battle
voice bank), and the HOME Menu banner's audio put back to Sega's jingle. The
rebuilt file system was compared against the English-voice build file by
file: the only differences are under `sound`. The DLC was rebuilt from the
same text and texture overlay with the 760 imported voice clips left out;
676 of its 701 contents are byte for byte the Japanese DLC, and the other
three differ from it only in their 12 text and texture files each.

What that means in play: story scenes, in-battle voices, character select,
the title-screen announcer, the HOME Menu jingle and the three DLC chapters
all play Sega's Japanese takes, and everything on screen is the same English
as the main release.

Rebuilt on 14 September 2026 as 1.0.13 / DLC 0.2.8, again as 1.0.14, and on
17 September 2026 as 1.0.15 with the line-break fix. Each time the recipe and
the file-by-file comparison were repeated on the new files, and none of those
builds touches a voice file. **1.1.0 did not rebuild this edition**: none of
its changes touched text or textures, only the English `sound` archive this
edition already replaces with Sega's Japanese one, so it stayed at **ENG
1.0.15 / DLC 0.2.8**, one version behind the English-voice build. **1.1.1
rebuilds it again**, because this build's text and art fixes are not voice
files: the same overlay that goes into the English-voice build goes into this
one, with `sound` swapped back to Sega's Japanese files the same way as every
earlier rebuild, and the file-by-file comparison repeated. This is the first
time since the split that both editions carry the same version stamp, **ENG
1.1.1 / DLC 0.2.10**; the HOME Menu jingle remains the way to tell them apart,
since the title screen no longer does. This rebuild has not been booted; its
files are verified byte for byte identical to the English-voice build's text
and art overlay, but it has not been run.

**1.1.2 rebuilds it again** with the same picture overlay as the English-voice build (the `sound` folder
stays Sega's Japanese one), and both editions read **ENG 1.1.2 / DLC 0.2.11**.

**1.1.3 rebuilds it again** with the same six replaced textures and the new stamp, and both editions read **ENG 1.1.3 / DLC 0.2.11**; this edition's 1.1.3 build has not been booted.

**DLC 0.3.3 rebuilds its DLC** the same way as the English-voice one: 57 contents instead of 701 (102,921,088 bytes), the same five text tables re-broken, the Suzuran plate fix, and the same Japanese voice streams as before. The earlier remark that 676 of its 701 contents are the Japanese DLC byte for byte describes the old layout. This DLC 0.3.3 build has not been installed or booted.

## Current build before this one: 1.1.0 / DLC 0.2.9

Three voice problems, all levelling issues rather than new recordings: some battle and DLC voice lines
were clearly quieter than the Japanese lines they replace, and the base game's story (Adventure) voices,
imported by the earlier fan build, had been pushed loud enough to clip on their loudest lines. All three
are fixed by `voice_relevel3.py` (story streams go through `import_story_voices.py`), each wave encoded
once from Steam's own recording.

**Battle, select, title-call and DLC voices** (1,641 tenp.bcsar waves plus 760 DLC clips). Each wave tries
up to three candidate encodes, from the loudest to the gentlest limiting, and takes the first whose worst
20 ms stretch is no more than 2 dB noisier (against Steam's recording) than the wave that shipped in
1.0.15. Quiet waves aim at the Japanese take's loudness; waves that were already fine stay within 0.1 LU
of 1.0.15. A wave where nothing qualifies keeps the 1.0.15 bytes exactly: 15 of the 1,641 tenp waves and
5 of the 760 DLC clips. Measured against the Japanese takes, battle waves within 1 LU went from 772 to
998 of 1,519, more than 2 LU under from 311 to 59, and more than 4 LU under from 65 to 8. DLC clips within
1 LU went from 479 to 538 of 760, more than 2 LU under from 95 to 20, more than 4 LU under from 20 to 5.
No wave in either set ended more than 0.1 LU quieter than 1.0.15.

**The base game's story voices** (2,321 MZV streams in `sound/stream`). 2,320 are re-imported from Steam's
recording, each aimed at the Japanese stream's loudness, trying the gentlest limiting first. The one
English-only stream (MZV_07_01_1_039) has no Japanese take and no matching Steam row, so it keeps its
shipped audio. Four streams whose Japanese take is more than 15 LU quieter than 1.0.15's keep 1.0.15's
level, and ten that can't reach the Japanese level at any gain keep 1.0.15's level with the least
processing that holds it. Clip events (three or more samples pinned at full scale) went from 117,198 across
the shipped streams to zero; streams within 1 LU of the Japanese take went from 672 to 2,306 of 2,320.
1.1.1 revisits this set a second time; see above.

**The LayeredFS zip now carries the English story voices for the first time.** The overlay behind every
earlier LayeredFS build held no story streams, so on a Luma3DS card the game played Sega's Japanese ones;
the built CIA and the xdelta routes always carried the English ones. From 1.1.0 the 2,320 streams are in
the overlay, and the LayeredFS zip is 171,228,121 bytes (1.0.15's was 42,849,354).

**Why 1.1.0 and not 1.0.16**: a 3DS title version keeps only four bits for its last number, so 1.0.15 was
the last 1.0.x build possible; 1.1.1 continues from there for the same reason.

**The Japanese-voice edition was not rebuilt for 1.1.0**, as above: it stayed at 1.0.15 / DLC 0.2.8 until
1.1.1.

What has been heard: the re-levelled battle shouts in a Versus match in Azahar (Tee), and samples of the
battle, DLC and story voices from the files. Every wave and stream was re-verified byte for byte on the way
into both CIAs, and a refuter independently re-decoded every story stream and DLC clip and a random sample of the battle waves against the tables. Not yet heard in a
story scene or on a console. The title screen read **ENG 1.1.0** and the DLC was **TMD 0.2.9**.

## 1.0.15 / DLC 0.2.8

The base game's Adventure dialogue, re-broken so no line runs past the edge of
its speech bubble. The DLC is unchanged; if you are already on DLC 0.2.8 you
only need the base files.

This is the width half of the bubble problem, and until now only the DLC had
been checked for it. The base text came from the earlier fan translation with
its line breaks set for a wider box, and 162 lines in 160 bubbles, spread
across Chapters 1 to 7 and the shared end-of-chapter script, were wide enough
to run into the border. They are all re-broken. **No word is changed, added or
dropped**; only where the breaks fall. Where the text no longer fits the number
of lines the bubble was scripted for, the height goes up too: 28 bubbles, one
byte each.

The cap is 193 pixels, which is not a guess. A player on a New 3DS XL
photographed one line at 204 pixels landing on the border and another at 193
drawing with 22 pixels to spare, so 193 is the widest width there is a
photograph of working. Line widths are summed from the game's own glyph table
for the scene, and against those photographs the model lands within 2 pixels of
what the console actually drew.

The reason this took until the third report is worth writing down. The tool that
measures bubble width was reading Sega's Japanese font for base chapters, where
every English letter misses the table and falls back to a default cell width, so
every base line came out as a meaningless number and the base was never
width-checked at all. The Latin glyphs live in the `_F1` companion archive, one
font per scene.

1.0.15 was not seen running anywhere before 1.1.0. It is line breaks in eight
text tables and 28 single script bytes, each verified byte for byte on the way
in and out of both CIAs. The title screen read **ENG 1.0.15** and the DLC
stayed **TMD 0.2.8**.

## 1.0.14 / DLC 0.2.8

The rest of the bubble work from [issue #1](../../issues/1), in the base game
this time. The DLC is unchanged; if you are already on DLC 0.2.8 you only need
the base files.

A speech bubble's height is not worked out from the text. Each scene script
sets it per line, and Sega's values were chosen for the Japanese. Where an
English line needs more lines than the Japanese did, the extra line falls
outside the bubble, which is what the DLC report showed. Every base scene
script was checked against that rule and two bubbles needed a taller box: one
in Chapter 1 and one in the shared end-of-chapter script. Two bytes in total,
and the two archives are otherwise byte for byte Sega's own.

Four more base bubbles hold English that runs to more lines than the bubble
implies, but Sega's own Japanese runs to the same number or more in those same
bubbles, so they draw the way the original game draws them and were left alone.

The two bubbles were not looked at in the engine; the edit is one byte in each of two
scene scripts, and both CIAs were compared against 1.0.13 file by file. The title screen reads **ENG 1.0.14**
and the DLC stays **TMD 0.2.8**.

## 1.0.13 / DLC 0.2.8

Two fixes from the first report in [issue #1](../../issues/1) (14 September
2026, a New 3DS XL running the Japanese-voice edition). Nothing else changed.

1. **EX chapter dialogue ran off the right edge of its speech bubble.** The
   three DLC story chapters (EX Acts 8, 9 and 10) took Sega's English lines
   from the Steam release with Steam's line breaks, and the 3DS bubble is
   narrower: about 215 pixels of text room, measured on the reporter's
   screenshots. 276 of the 734 English bubbles had at least one line too
   wide. DLC 0.2.8 re-breaks those bubbles onto two or three lines so that no
   line is wider than 205 pixels. The words are Sega's and unchanged; only
   where the lines break has moved, and Sega's own Japanese script already
   uses three-line bubbles in the same scenes. The base game's chapters 1 to
   7 were left alone here. That was a mistake: they draw through a different
   font, and the tool was reading the wrong one for them, so they were never
   width-checked at all until 1.0.15.
2. **The "Time Up" call in Party mode was drawn as slices.** The game draws
   that graphic as six separate sprites, one per Japanese character, and 1.0.12
   had painted "TIME UP!" across the whole texture, so each sprite showed a
   piece of it. 1.0.13 uses Sega's own "TIME!" art from the Steam release, cut
   into one letter per sprite.

Files changed: base game 2 (the title screen stamp and the Party-mode texture
archive), DLC 3 (the three chapter text tables). Both CIAs were compared
against 1.0.12 / 0.2.7 file by file and differ in exactly those. The
Japanese-voice edition of this build was confirmed on a New 3DS XL on 14
September 2026, and again on the same console on 16 September (issue #1);
the change is line breaks in three text tables and one
texture, each verified byte for byte on the way in and out of the CIAs. The
Japanese-voice edition was rebuilt the same way and carries the same two
fixes; its release files now read 1.0.13 / 0.2.8. The title screen reads **ENG
1.0.13** and the DLC is **TMD 0.2.8**.

## 1.0.12 / DLC 0.2.7

A texture quality pass, nothing functional. The textures this patch draws
itself and that the game stores compressed (ETC1) had gone through a small
encoder that took each block's average colour and stopped there. 1.0.12
re-renders them with an encoder that searches for the best colour per block
and ignores the pixels the game never shows, so the edges of white lettering
on coloured plates come out cleaner. It covers fewer textures than I expected
when I started: eight in total. Base game: the "New Record" card and the rank
plates on the Puzzle League standby screen. DLC: the six EX chapter plates on
the Adventure map (Act number and title for each of the three chapters).
Every other file is byte-identical to 1.0.11 / 0.2.6; the title screen reads
**ENG 1.0.12** and the DLC is **TMD 0.2.7**.

Checked in Azahar. The hardware confirmation from 1.0.11 covers everything
except these eight textures. If you already have 1.0.11 and DLC 0.2.6 there's
no need to update; the difference is slightly sharper lettering on those
screens.

## 1.0.11

The first run on real hardware (a New 3DS, 6 September 2026) found a bug that
had been in every build: the error and system dialogs showed the wrong
message. The game's error table (`tenp/text/error/errorJapanese.mtx`) had a
blank entry at position 1, inherited from the earlier fan translation's files
that this project built on, so every message after it was drawn one slot late.
On a first launch that looked like "Could not read data. Turn off the power and
reinsert the SD Card." with Yes and No buttons, when the game was actually
asking whether to use SpotPass. 1.0.11 realigns the table to Sega's original
38 entries, same English text, right slots. The other 29 base text tables and
all 30 DLC tables were checked against the originals and match. Nothing else
changed; the title screen reads **ENG 1.0.11**. Confirmed on the console: the
SpotPass question now reads as itself.

If you answered that first-launch question on 1.0.10 without knowing what it
was, it was the SpotPass opt-in; the setting is in Options.

## 1.0.10

The build has moved on from 1.0.1 through 1.0.6 above. **Booted in the
Azahar emulator**: base and DLC both run, and the text pipeline works in the
engine: checked on the Options screen, the Adventure map, the DLC chapters,
and the Versus result screen, all in English. Real hardware is still
untested.

1.0.2 (below) added a full texture survey, a second label pass, and two more
imported voice sets. 1.0.3 fixed the character-select pick lines, the
title-screen announcer, the boot notice screen, the DLC map plates, and the
Endless-mode record card. 1.0.4 fixed the bottom-screen boot notice column,
refit the DLC map plates in a condensed font, and re-encoded all 37 battle
banks to Sega's sample rate. 1.0.5 fixed the match-end hang by compacting the
font atlases. 1.0.6 replaced the Swap-mode call logos with Sega's official
English logo art and moved the bottom-screen boot notice text a further 21
px left. 1.0.7 replaced the Swap-mode call logos and moved the boot notice text; 1.0.8:

- **A sweep of the Steam release's English textures for Sega's official
  art.** Because Steam's English atlases are laid out differently from both
  the 3DS atlases and Steam's own Japanese atlases, sprites are matched by
  their text instead of their position. 222 hand-redrawn labels are replaced
  with Sega's official English sprites, including the Broadcast Station and
  Club mode pills (Fusion, Swap, Party, Big Bang, Marathon, Sprint, Ultra,
  Endless Puyo, Endless Fever, Tiny Puyo) with their proper two-tone
  outlines, coloured category rows, Yes/No buttons, and Puzzle League
  headers. Labels where the Steam sprite would be unreadable or clash in
  style keep the hand redraw.
- **The Replay Report badge rows (all 11)** are now Sega's official English
  art: Epic Showdown!, Master Battle!, Regional Battle!, Must Watch!, Major
  Upset!, Amazing Match!, Huge Comeback!, Back-n-Forth!, Surprise Win!, Great
  Match!, Rank Up!
- **The 15 Puzzle League rank pills** (Grand Master, Platinum, Golden,
  Legend, Superstar, Star, Virtuoso, Elite, Professional, Wizard, Ace,
  Amateur, Rookie, Beginner, Student) are now Sega's official English art;
  these were still Japanese and hadn't previously been listed as a known
  leftover.
- **The Broadcast Station TV logo** is now Sega's official "World Broadcast"
  mark. Earlier notes called this the "Replay TV" logo and said it was
  artwork left Japanese; that isn't true any more.
- **Base game**: title screen now reads **ENG 1.0.7**; the built CIA reports
  1.0.7.
- **`PuyoPuyoTetris-DLC-patched.cia`** stays **TMD 0.2.4**.

1.0.8 fixed the in-battle and DLC voice loudness, reported as quiet next
to the story voices:

- Measured with `voice_levels.py` (peak and RMS in dBFS): Sega's Japanese
  3DS takes run about -11 dBFS RMS with peaks near 0 dBFS (heavily
  limited); the imported base voice clips sat 5 to 11 dB below that in
  RMS, and the DLC story clips about 7 dB low, in both cases with peaks
  already close to full scale, so a flat gain would have clipped.
- Fix: gain each clip to the RMS of Sega's Japanese take of the same line
  through a look-ahead peak limiter, then re-encode. Base battle/select/
  title voices now average 1.2 dB below Sega's takes (62 of 63 banks
  re-levelled); DLC story clips about 1.3 dB below (734 clips
  re-levelled). Pitch and timing untouched.
- **Base game**: title screen now reads **ENG 1.0.8**; the built CIA
  reports 1.0.8.
- **`PuyoPuyoTetris-DLC-patched.cia`** is now **TMD 0.2.5**.
- Nothing else changed: text, textures and atlases are as in 1.0.7.
- Still Japanese, deliberately or not yet: a few merged/rotated strings on
  the league result screen (vertical "you lose"/"congratulations" art), the
  replay-speed hint strip (not found anywhere in the Steam data), the three
  DLC voice lines (in English since 0.3.4), decorative screenshot thumbnails,
  and the small "New Record" ornament.
- One stability report from testing: starting a local
  Multiplayer host and backing out crashed the emulator (an emulator-side
  assertion, not the patch).
- Install order is unchanged: Japanese base, then patched base (or
  LayeredFS), then the Japanese v1.2.0 update (code only), then this DLC.
  The withdrawn update-title CIA note above still applies: do not use it.

1.0.9 redid the voice loudness fix, within hours of 1.0.8:

- **The 1.0.8 fix should be replaced.** It matched levels by running gain,
  a limiter, and a DSP-ADPCM re-encode three times per clip, which stacked
  four generations of encoder error. Both the 1.0.8 base voices and the DLC
  0.2.5 voices came out sounding muffled and gritty next to Sega's takes.
- **Fix: a single clean encode.** Gain and limiting are now done in
  floating point on the decoded audio, iterated until the level matches
  Sega's Japanese take, and DSP-ADPCM is encoded exactly once. Base
  battle/select/title voices now average about 1 dB below Sega's takes (62
  of 63 banks re-levelled); DLC story clips about 1.1 dB below (760 clips
  re-levelled). Pitch and timing untouched.
- **Base game**: title screen now reads **ENG 1.0.9**; the built CIA
  reports 1.0.9.
- **`PuyoPuyoTetris-DLC-patched.cia`** is now **TMD 0.2.6**.
- Nothing else changed since 1.0.8.
- If you installed 1.0.8 or DLC 0.2.5, replace them with 1.0.9 and 0.2.6.

1.0.10 changed the HOME Menu banner only:

- **The HOME Menu banner now shows Sega's official English "PuyoPuyo" logo**
  instead of the Japanese one, built from Sega's own banner with only the
  logo swapped, Sega's TETRIS art untouched. This lives in the locally
  built CIA only; LayeredFS cannot carry a banner, so nothing public
  changes apart from the version stamp.
- **Base game**: title screen now reads **ENG 1.0.10**; the built CIA
  reports 1.0.10.
- **`PuyoPuyoTetris-DLC-patched.cia`** stays **TMD 0.2.6**.
- Nothing else changed since 1.0.9.

---

# Earlier versions, 1.0.3 to 1.0.10

These entries used to live in TESTING.md, which is about what has been checked rather than
what changed. They are the only record of these builds and are kept here verbatim.

## What changed in 1.0.3

Found by the user playing 1.0.2 in Azahar on 2026-09-04, fixed the same day:

- **Character-select pick lines**: the fan patch had replaced only 15 of the
  24. All 24 are now from Steam's English pick bank, verified by duration
  match 24 of 24 (`work/import_select_voices.py`).
- **The title-screen announcer at boot** (sound bank 143, four takes) was a
  3DS-only bank; Steam's title_set_bank matched all four takes by duration,
  so the English takes are in (`work/import_title_set.py`).
- **The boot notice screen** was cut off on screen because the game shows
  only the left part of the texture; it is re-wrapped into the 290 px column
  the Japanese occupied (`work/notice.py`).
- **The DLC map plates** were cut off for the same reason; the English is now
  fitted into the measured Japanese ink window (`work/dlc_plates.py`); the
  long names are small (8 to 9 px).
- **The Endless-mode record card** ("Best Record", "This Run", "beaten" after
  the count) is redrawn by a dedicated script (`work/record_card.py`) that
  inpaints the gradient plates.

## What changed in 1.0.4

Found by the user playing 1.0.3 in Azahar on 2026-09-04, fixed the same day:

- **The boot notice screen was still cut off on the bottom screen**: the
  bottom screen shows a narrower window of the texture (x 70 to 315) than the
  top screen (x 60 to 350). Each half now has its own column
  (`work/notice.py`).
- **The DLC map plates** were width-fitted in a wide font and came out short
  next to Sega's "Act 1" plate. They now use Bahnschrift Bold Condensed with
  Sega's dark-green outline, fitted height-first: small plates 15 to 16 px,
  titles 14 px, "An Interstellar Dream" 11 px (`work/dlc_plates.py`).
- **Sound**: the 13 battle banks the fan patch had already made English
  carried odd per-wave sample rates (24600, 23500, 10000 Hz and so on; 236
  waves) where Sega's are 32000 Hz. All 13 are re-imported from Steam at
  Sega's rate (`work/import_fan_banks.py`), so all 37 battle banks are now
  this project's own encode: 1,517 waves, all 32000 Hz, verified.

## What changed in 1.0.5

Found by the user playing Versus matches in Azahar on 2026-09-04, bisected and fixed the same day:

- **The match-end hang is fixed.** Versus matches hung at the win/lose screen (the emulator sat at 0 FPS); Marathon never hung. The cause was the per-section font atlas fix, which had replaced any incomplete atlas member with a whole donor atlas: a 32 KB, about 130 glyph, 512x128 member could become a 131 KB, 820 glyph, 512x512 one. 60 of 101 members in the base overlay had more than doubled this way, 126 in the DLC. The Versus result screen loads three such members at once (tenp/text/win_dialogue) and stopped there. The fix is a new tool, `work/atlas_compact.py`, which subsets every swapped member down to the glyphs its section actually uses plus printable ASCII, in the donor's own cell geometry, on the smallest power of two bitmap that fits and never smaller than Sega's original. Its self test subsets Sega's own atlas to its full glyph set and reproduces it byte for byte. Result: base atlas bitmaps went from 7.4 MB to 2.0 MB across 80 members, DLC from 16.5 MB to 2.7 MB across 126 members. The user played Versus matches on the compacted build with no hang, and the winner dialogue rendered in English. One thing learned along the way: a donor can declare more glyphs than its bitmap has cells (one donor claimed 820 glyphs on a 720 cell bitmap), so indices past the last cell point outside the bitmap; the compactor drops those (one fullwidth question mark was affected).
- **The version stamp on the title logo** is now 11 px tall in the strip's full height instead of 7 px (`work/stamp_title.py`).
- **The bottom-screen notice** moved 3 px left.
- **The Swap-mode "Puyo Puyo"/"Tetris" call banners** were tried again in English and reverted: the game layers that banner from two textures and the redraw looked wrong, so it stays Sega's art. Still Japanese, as noted above.

## What changed in 1.0.6

- **The Swap-mode "Puyo"/"Tetris" call logos are now Sega's official English
  logo art**, not a hand redraw. Steam's `data/tenp/swap/swap2p/swap2p_e.narc`
  (member 3, a `tppk` container of DDS/DXT5 textures) carries a 1024x1024
  texture that is the same layout as the 3DS's `pla_swap_notice_d4444` at four
  times the size, with "Puyo" and "Tetris" where the 3DS has the Japanese
  marks. `work/swap_logos.py` scales Sega's two logos down 4x into the 3DS
  texture, touching only the logo cells (rows 102..132); the curved "PUYO
  PUYO / TET RIS" lettering and everything else is unchanged, still Sega's
  art. The earlier note that this banner stays Japanese no longer applies.
- **The bottom-screen boot notice text** moved a further 21 px left in three steps while testing, so it sits under the top-screen text
  (`work/notice.py`, bottom column centre 166).
- **The mixed-mode (Tetris side) HOLD/NEXT labels** were checked because they
  looked clipped in the emulator. The texture (`tenp/mix/mix2p/mix2P.narc`) is
  byte-identical in the Japanese original, the fan build, and this patch, and
  the user confirmed the PC version shows the same clipping, so this is
  Sega's own design and was left as shipped; a redraw was made and discarded.
- New rule: Steam's `*_e.narc` archives carry the official English textures
  (DDS/DXT5 inside `tppk` containers); check them before hand-drawing any logo.

## What changed in 1.0.7

A sweep of the Steam release's English textures for Sega's official art,
matching by text instead of position since Steam's English atlases are laid
out differently from both the 3DS atlases and Steam's own Japanese atlases:

- **222 hand-redrawn labels replaced with Sega's official English sprites**,
  including the Broadcast Station and Club mode pills (Fusion, Swap, Party,
  Big Bang, Marathon, Sprint, Ultra, Endless Puyo, Endless Fever, Tiny Puyo)
  with their proper two-tone outlines, coloured category rows, Yes/No
  buttons, and Puzzle League headers. Labels where the Steam sprite would be
  unreadable or clash in style keep the hand redraw.
- **The Replay Report badge rows (all 11)** are now Sega's official English
  art: Epic Showdown!, Master Battle!, Regional Battle!, Must Watch!, Major
  Upset!, Amazing Match!, Huge Comeback!, Back-n-Forth!, Surprise Win!, Great
  Match!, Rank Up!
- **The 15 Puzzle League rank pills** (Grand Master, Platinum, Golden,
  Legend, Superstar, Star, Virtuoso, Elite, Professional, Wizard, Ace,
  Amateur, Rookie, Beginner, Student) are now Sega's official English art;
  these were still Japanese and had not previously been listed as a known
  leftover.
- **The Broadcast Station TV logo** is now Sega's official "World Broadcast"
  mark. Earlier notes called this the "Replay TV" logo and said it was
  artwork left Japanese; that is no longer true.
- Still Japanese: the replay-speed hint strip (not found anywhere in the
  Steam data), the three DLC voice lines (in English since 0.3.4), the
  name-entry keyboards by design, the vertical league result art, decorative
  screenshot thumbnails, and the "New Record" ornament.

## What changed in 1.0.8

The user reported the in-battle and DLC voices sounded quiet next to the
story voices. Measured with `work/voice_levels.py` (peak and RMS in dBFS,
decoded straight from the CSAR/CSTM): Sega's Japanese 3DS takes run about
-11 dBFS RMS with peaks near 0 dBFS (heavily limited); the clips imported
from Steam's PCM sat 5 to 11 dB below that in RMS, at about -18 dBFS RMS,
with peaks already close to full scale, so a flat gain would have clipped.
The DLC story clips were about 7 dB low the same way.

Fix: `work/voice_gain.py` (base CSAR banks) and `work/voice_gain_dlc.py`
(DLC CSTM stream clips) gain each clip to the RMS of Sega's Japanese take of
the same line, through a look-ahead peak limiter (ceiling -0.5 dBFS, 1.5 ms
look-ahead, 60 ms release), then re-encode DSP-ADPCM. Three passes each,
since the limiter gives some loudness back on every pass.

- Base battle/select/title voices: 62 of 63 banks re-levelled, now averaging
  1.2 dB below Sega's takes (range -3.1 to +2.4 dB); the title announcer bank
  was already louder than Sega's and was left alone.
- DLC story clips: 734 clips re-levelled, now about 1.3 dB below Sega's takes.
- Pitch and timing untouched. The remaining gap is the limiter: my re-encoded
  takes are less compressed than Sega's.
- Nothing else changed: text, textures and atlases are as in 1.0.7.

## What changed in 1.0.9

The 1.0.8 loudness fix ran gain, limiter, and DSP-ADPCM re-encode three
times per clip to match Sega's levels, since the limiter gave some loudness
back on every pass. That stacked four generations of encoder error, and the
user heard the result as muffled and gritty next to Sega's takes.

Fix: `work/voice_gain_clean.py` decodes the once-encoded import audio,
iterates gain and look-ahead limiting in floating point until the RMS meets
Sega's Japanese take, and encodes DSP-ADPCM exactly once. Measured with
`work/voice_gain_clean.py snr`: the 1.0.8 waves ran 18 to 25 dB
signal-to-noise against the intended audio; a single clean encode runs 31
to 36 dB.

- Base battle/select/title voices: 62 of 63 banks re-levelled, now averaging
  1.0 dB below Sega's takes (range -4.5 to +2.4 dB); the title announcer
  bank was left alone, as before.
- DLC story clips: 760 clips re-levelled, now about 1.1 dB below Sega's
  takes.
- `voice_gain.py` and `voice_gain_dlc.py` (the old three-pass tools) are
  kept only as a record and are not used anymore.
- Nothing else changed since 1.0.8.

## What changed in 1.0.10

The HOME Menu banner now shows Sega's official English "PuyoPuyo" logo
instead of the Japanese one. This lives only in the locally built CIA;
LayeredFS cannot carry a banner, so nothing public shows it. Nothing else
changed since 1.0.9.

---

# Testing record

How each part was checked, version by version, up to 1.1.10 and DLC 0.3.4. This used to be in TESTING.md and RELEASE_NOTES.md, which now hold the short version. Each entry was written when that version came out, so an older one can say something hasn't been seen that has been since.

## How each part was checked

| What | How it was checked |
|---|---|
| Adventure bubble line widths | measured through each scene's own Latin atlas and calibrated to within 2 px against console photographs; every drawn line is at or under 193 px as of 1.0.15; parts of nine scenes from Acts 2 to 7 were seen in an emulator with 1.1.9, and many of the other bubbles haven't been seen running |
| 1.0.14 bubble raises | the Chapter 1 bubble was photographed drawing correctly on a New 3DS XL on 17 September 2026; the shared end-of-chapter script bubble has not been seen running |
| 1.1.1's re-worded lines | the lines that had still carried the earlier fan translation's wording now carry Sega's; rewrapped and, where needed, given a taller bubble the same way as 1.0.15's fix; the opening scene of Chapter 1 played in Azahar on 28 September 2026, and its re-worded first line ("This is not good!") was seen and heard there; most of the other re-worded lines haven't been seen on screen yet |
| Text, base and DLC | verified per font atlas section; **seen in the engine 2026-09-04** on the Options screen, Adventure map, and DLC chapters |
| Font atlas swaps | verified by rendering the shipped text through the shipped atlas; confirmed on-screen where the boot below reached |
| Battle, DLC and story voices | decoded back and compared to source; never heard on hardware. All 37 battle banks are this project's own encode at Sega's 32000 Hz (1,517 waves, verified); the 13 re-imported for 1.0.4 fix a sample-rate mismatch the fan build had left in; 1.1.0 re-levels the quiet battle and DLC voices and re-imports the crackly base-game story voices; 1.1.1 re-levels the base-game story voices a second time, gentler, toward the Japanese level; each pass re-verified byte for byte, but not yet heard outside this project |
| 1.1.1's art (mission "New!" tag, Broadcast Station badges, DLC shop sign and icon) | rendered and reviewed as images; the "New!" tag and the DLC shop sign (stage preview and a live match) seen in Azahar on 28 September 2026; the Broadcast Station badges only as images, since those screens are online |
| Character-select pick lines and title-screen announcer | verified by duration against Steam and I checked them by ear from the decoded clip |
| 1.1.10 | both built base CIAs compared file by file with the 1.1.9 ones: only the HOME Menu banner and the title picture with the version stamp differ. A second check with separately written code gave the same result. Each base patch was applied to the real source and to copies with changed header bytes, and gave the built file every time. In Azahar with a US HOME Menu, 27 December 2026: both editions show the new logo with no white cloud and start. The English-voice edition was installed on an original 3DS and the logo looks right there. Not seen: anything else in 1.1.10 on a console, the logo on a Japanese HOME Menu, and the Japanese-voice edition on a console |
| 1.1.9 | both built base CIAs compared file by file with the 1.1.8 ones: eleven files differ: nine with redrawn pictures or letters, one with the pop-up line, and one with the title screen stamp. The sound files and the program file are identical. I compared the pictures side by side with the originals. In Azahar, 25 and 26 December 2026: both editions start and show ENG 1.1.9, and the redrawn Solo Arcade and Challenge previews are in English and look right. The star goals on four Adventure mission cards (points, a level and a time), the wins line on the Stats screen, "Ready?" in Versus and Swap, and "Game Type" and "Win Condition" on the Adventure map also look right. I saw the Multiplayer picture only through a test copy, by putting it on the Solo Arcade tiles. Parts of the opening scenes of Acts 2 to 7 (only Act 3's as far as its last line) and of three later story scenes also came up on screen in the English-voice edition, with test copies that move a later scene to the start of the story: no line I saw left its bubble. Not seen: the "Act 2" pop-up, the cleaned-up "to Clear" on Tetris mission targets, the Multiplayer Arcade menu itself, the Puzzle League heading. Installed on an original 3DS on 27 December 2026 (English-voice edition, with DLC 0.3.4) and it runs; the changed screens were not gone through one by one |
| 1.1.8 and DLC 0.3.4 | every file in the four built CIAs compared with the 1.1.7 / 0.3.3 ones: only planned files differ, and in the text files only planned lines. The 763 English DLC story voices each matched by waveform to Sega's PC recording of the same line. Edited pictures looked at beside the originals. In Azahar (English-voice edition): menus, all the lessons, and the opening scenes of EX chapters 8 to 10, with the DLC's files laid over Sega's full DLC, because the DLC doesn't run there as released. The four patch zips were unpacked and applied and give the released files; the two LayeredFS zips were compared file by file. Installed on an original 3DS on 27 December 2026 together with 1.1.9. Not seen: the changed voices in the game, EX chapter 9 from scene 2 on, the club greetings, the Japanese-voice edition running |
| The DLC patch file | the steps in its readme were run as written, on a copy of the DLC dump with its console-specific bytes changed; both editions give the released DLC. The patch files up to 0.3.3 were made against a kind of file that Batch CIA 3DS Decryptor, the tool their readme named, doesn't make, so following the readme didn't work |
| DLC 0.3.3's trim (701 contents down to 57) | Sega's DLC has 701 content slots and only 57 carry anything; the other 644 are identical empty placeholders, and each slot costs about 0.1 s at start. Measured on one tester's console (issue #1, 21 and 22 October 2026): no DLC installed 6.74 s, Sega's untouched DLC 91.9 s (1 min 32 s), the trimmed 57-content build 11.84 s. A test build with the same 57 contents (version 0.3.2) was played through on that console on 22 October 2026: all DLC skins, stages and EX chapter 8, no crashes. Both 0.3.3 CIAs were read back with a separate parser, 81 of 81 checks passing, and differ from the previous build only in five text tables. Not covered: a player has since installed 0.3.3 on a console and EX chapter 10 played, and nothing else in it has been reported; the Japanese-voice DLC 0.3.3 has not run; installing over an older 701-content DLC, and a save made with the full DLC, were not isolated by the one hardware test (the tester's report is the only evidence); the ticket still lists all 1,024 content indices while the file lists 57 (the test build had the same); the 0.3.3 patch file couldn't be applied by following its readme (see the row above) |
| DLC 0.3.3's re-broken lines (27 in EX chapters 8 to 10) and the Suzuran plate | only the line-break positions moved, the words are the same; widths came from a width model matched to a tester's captures to within a few pixels, and the lines have not been seen in the game. The 27 are at most 227 px wide against the 255 px limit I used for result quotes, but that limit rests on calibration records that disagree (the clip point lies somewhere between 251 and 277 px), so about ten unchanged long quotes at 250 to 255 px (chapter 9 quotes 0, 2, 4, 8, 14 and 19, chapter 8 quotes 3 and 17, chapter 10 quotes 11 and 15) might sit at the edge of their box. One chapter 9 result quote (the Back-to-Back Tetris hint, entry 3) needs four lines; no result quote has used four before, and where the fourth line lands has not been seen. I have no report yet on whether the smaller Suzuran name now sits inside its plate |
| 1.1.7's stage-clear lines | both built CIAs read back against the shipped 1.1.6 CIAs: exactly 4 files differ (3 text files and the title screen stamp); sizes unchanged; in each text file one line differs and only a space and a line break swap places; every stage-clear line re-measured, none close to the edge; the new text shown in the Versus-result bubble in Azahar, not in a real stage clear. Not seen: a real stage clear, the speaker's name tag on that screen, a console. |
| 1.1.6's Adventure line breaks | both built CIAs read back against the shipped 1.1.5 CIAs: exactly 22 files differ (14 text files, 7 Adventure script files that only change one bubble-height digit each, and the title screen stamp); sizes unchanged; in the 77 changed lines only a space and a line break swap places, the words are identical; every Adventure bubble and mission panel re-measured against box widths I measured in the emulator, none left over the limit except four that Sega's own layout already has too tall (same in the Japanese original) and one mission panel a little closer to the edge than the rest; an independent reviewer with its own parsers got the same result. In an emulator the title screen reads ENG 1.1.6, and the exact new text of 18 bubbles and 6 mission panels, placed into bubbles and panels of the same kind in stage 1, sits clear of the arrow or the panel edge. A player's console captures (Old 3DS) show the stage 3-4 bubble and the Big Bang panel fixed. Not seen: the changed bubbles that only appear later in the story. |
| 1.1.5's line breaks | both built CIAs read back against the shipped 1.1.4 CIAs: exactly four files differ (three text files and the title screen stamp), only the intended entries differ inside each text file, file sizes unchanged, same words with only line breaks moved; new longest lines measured inside their boxes on the width model; an independent reviewer with its own parsers got the same result. In an emulator I saw the Puzzle League caption on three lines inside the screen and five of the nine Versus quotes inside the bubble. Tee's profile looks right in a player's console capture of 1.1.6. Not seen: the other four quotes |
| 1.1.4's combo bar | both built CIAs read back against the shipped 1.1.3 CIAs: 26 of 26 checks passing, exactly two files differ (the combo bar archive and the title screen stamp), the combo bar picture equals the Japanese original byte for byte and the chain notice equals 1.1.3's; an independent reviewer with its own parsers got the same result. Booted in Azahar (English-voice edition) as far as the title screen, which reads ENG 1.1.4; the bar not seen next to a number, and not tried on a console |
| 1.1.3's redrawn pictures (the combo bar and chain notice, the replay speed hint, the Magic School gate sign) | each one decoded back out of the built CIAs of both editions and compared with its source image, 46 of 46 checks passing, and the files that changed compared against 1.1.2's; checked in Azahar on 23 October 2026 (English-voice edition) only for the title stamp and for a letter on both gate pillars in the Staff Roll. Not seen: the combo bar and the CHAIN!/LINES notice (neither came up in a match), the replay speed hint (no saved replay), the gate in battles or cutscenes, or anything on a console |
| 1.1.2's redrawn pictures (111) | each one decoded back out of the patched archives and out of the built CIAs and compared with its source image, 111 of 111 matching in both editions with 0 failures; the title stamp read back out of the built base CIAs as an image; checked on an emulator only (Azahar, English-voice edition). First pass, on an earlier 1.1.2 build: the title stamp, main menu tiles, Options, Solo Arcade tiles, Versus setup and rules panel, pause menus, My Data and the Adventure mission panel with its "New!" tag, all in English. Second pass, on the final build: the "Ready" call whole in Endless Puyo, Endless Fever, Marathon, Sprint, Tiny Puyo and Ultra, the main menu Online tile preview ("Must Watch!", "Choose a replay"), the My Data Options tile preview (Location "Tokyo") and the Endless Puyo Puyo mode card, with no crash, freeze or garbling. Not seen: "Ready" in a versus match (the pass was cut short), the DLC chapter strips, the tournament card, or anything on a console |
| Online UI textures | rendered and reviewed as images; not yet confirmed in the engine beyond the screens above |
| Boot notice and DLC plates | seen in the engine (Azahar); Endless-mode record card not yet checked |
| Title version stamp | seen in Azahar and in the tester's console screenshots through 1.1.0; **ENG 1.1.1** seen in Azahar on 28 September 2026; **ENG 1.1.2** read back out of the built CIAs as an image and seen in Azahar on an earlier 1.1.2 build (English-voice edition), not yet on a console; **ENG 1.1.3** read back out of both built CIAs and seen on the title screen in Azahar on 23 October 2026 (English-voice edition) |
| Update-title packaging | structurally correct, booted in Azahar, **ignored by the game**: withdrawn |
| Versus result screen | **I saw it in the game on 2026-09-04**: no hang, winner dialogue in English after the atlas-compact fix |
| Emulator | **booted 2026-09-04**: Options screen, Adventure map, DLC chapters, Versus result screen, all in English. Later emulator runs, before the first hardware boot, also showed the boot notice screen and the Swap-mode call banners in English |
| Real hardware | **booted 2026-09-06 (New 3DS) and 2026-09-07 (New 3DS XL, original 3DS)**, a few games played; DLC Adventure chapters played on a New 3DS XL on 14 and 16 September 2026, and Chapter 1 through to its end on 17 September (issue #1); no full story playthrough yet; 1.1.0's re-leveled battle shouts heard in a Versus match in Azahar, not yet on a console; 1.1.1 was booted in Azahar on 28 September 2026 (title screen, a Versus match on the DLC stage, Adventure Act 1); 1.1.2 and 1.1.3 have been checked on an emulator only, not yet on a console; 1.1.6 has run on an Old 3DS (Tee's profile, the stage 3-4 bubble and the Big Bang panel look right there); DLC 0.3.3 is installed on a console and its EX chapter 10 plays; 1.1.9 and DLC 0.3.4 (English-voice edition) were installed on an original 3DS on 27 December 2026 and run; 1.1.10 (English-voice edition) is installed there too, and only its HOME Menu logo has been looked at |
| Japanese-voice edition | booted in Azahar on 13 September 2026; **confirmed on a New 3DS XL on 14 September 2026** by the player who asked for it; rebuilt alongside every base update through 1.0.15 with the same line-break fix; 1.1.0 did not touch it, so it stayed at 1.0.15 / DLC 0.2.8; 1.1.1's text and art fixes aren't voice files, so it moved to 1.1.1 / DLC 0.2.10; 1.1.2's redrawn pictures aren't either, so it moved with the English-voice build to 1.1.2 / DLC 0.2.11; 1.1.3's pictures aren't voice files either, so it moves to 1.1.3 / DLC 0.2.11, and then to DLC 0.3.3 with the trimmed contents and re-broken lines; none of those four builds of this edition has been booted, in Azahar or on a console (the 1.1.2 and 1.1.3 emulator passes were on the English-voice edition only). 1.1.8 / DLC 0.3.4: built and compared file by file the same way, not started. 1.1.9: started in Azahar on 26 December 2026; the title screen, main menu, Solo Arcade and Challenge menus looked right, the voices were not listened to, and it hasn't been on a console yet. 1.1.10: started in Azahar on 27 December 2026 with the new logo showing right; not on a console yet |
| File verification | every file is verified byte-for-byte on the way in and back out of the CIA, and all the writers reproduce the game's own files byte-identically |

## What had not been seen, version by version

- 1.1.9 is finished, and I've compared the built files with 1.1.8: only the planned changes are in them. In an emulator both editions start, and in the English-voice one the mission card, the Stats line, "Ready?", the Adventure map labels and the Solo Arcade previews look right. I haven't seen the "Act 2" pop-up, the Multiplayer previews on their own menu, or the Puzzle League heading, which is on an online screen. It has since been installed on an original 3DS and runs.
- For 1.1.8 and DLC 0.3.4 I compared the built files with the release before: only the planned changes are in them. I've gone through the menus, the lessons and the opening scenes of EX chapters 8 to 10 in an emulator, on the English-voice edition. They have since been installed on an original 3DS, and the game runs. I haven't heard the changed voice lines in the game. The club greetings only showed in online clubs, and the servers have closed, so I can't check those on a screen.
- DLC 0.3.3 installs on a console and EX chapter 10 plays. EX chapters 8 and 9 and the Japanese-voice DLC haven't been reported on yet. One chapter 9 quote needs four lines, and a few long quotes may still touch the edge of their box.
- 1.1.7's stage-clear line breaks: I've seen the new text on screen only in the Versus-result bubble, which is the same white bubble, because my save can't reach a real stage clear. The speaker's name tag on that screen I haven't looked at. If a stage-clear line still touches the edge on your setup, tell me which one.
- 1.1.6's Adventure line breaks: I've seen the new text on screen only in bubbles and panels of the same kind in stage 1, with test copies, because my save can't reach stage 3-4 or Big Bang. A player's console captures show the stage 3-4 bubble and the Big Bang panel fixed. Of the bubbles later in the story, I've only seen those in parts of nine scenes from Acts 2 to 7, in an emulator with test copies. One mission panel, "Beat Draco Centauros!", ends a little closer to the panel edge than I'd like, but inside it. If a line still runs under an arrow or past an edge, tell me which screen it was.
- 1.1.5's line breaks: I've seen the Online caption and five of the nine Versus quotes in an emulator. Tee's profile looks right in a player's console capture. The other four quotes I haven't seen on a screen; I checked them against the same width measurements. A few other lines in the game end close to a box edge; I haven't looked at all of those on a screen.
- 1.1.4's one change, the combo bar, is Sega's original picture put back. The English-voice edition boots in Azahar and the title screen reads ENG 1.1.4, but I haven't seen the bar next to a combo number. I read it back out of both built files and it matches the Japanese original byte for byte. 1.1.3's other picture fixes were checked by reading the pictures back out of the built files, plus an Azahar run that showed the title screen and a letter on both gate pillars in the Staff Roll. The CHAIN!/LINES notice hasn't come up in a match yet, and I haven't seen the replay speed hint or the gate in battles and cutscenes. That run was on the English-voice edition; the Japanese-voice edition of 1.1.3 and 1.1.4 hasn't been booted.
- 1.1.2 was checked on an emulator only, not on a real console. In Azahar (English-voice edition) the menus and tiles, Options, Versus setup, My Data, the Adventure mission panel and the "Ready" call all showed English, with no crash, freeze or garbled screen. Not seen in that check: "Ready" in a versus match (seen since, in 1.1.9), the DLC chapter strips, the tournament card, the Japanese-voice edition and a console.

## Longer entries for 1.1.0 to 1.1.10

- **1.1.10 / DLC 0.3.4**: the English logo on the HOME Menu has a 3D shape of its own, so the white cloud around "PuyoPuyo" is gone. Inside the game only the title stamp changed. Both editions. Coming from 1.1.9, redo the base patch; a Luma folder can't change that logo, so there it's only a new version number. The DLC and the program are unchanged. If your DLC is older than 0.3.4, update it too.
- **1.1.9 / DLC 0.3.4**: the star goals on the Adventure mission card have their units back, and the wins line on the Stats screen has its labels. "Ready?" and two Adventure map labels are redrawn. One pop-up now says "Act 2". The preview pictures on the Solo and Multiplayer Arcade tiles are in English, and so is a heading on one Puzzle League results screen. Both editions. The DLC and the program file are unchanged. Coming from 1.1.8, redo the base patch or download LayeredFS again; the DLC stays as it is. If your DLC is older than 0.3.4, update it too.
- **1.1.8 / DLC 0.3.4**: DLC voices back in step with the text (20 lines) and three Japanese ones now English (English-voice edition); 53 DLC story lines and a stage title corrected; lesson, hint, Online Shop and league text fixed; about 50 pictures and 33 DLC shop icons cleaned up; club greetings in English; the DLC patch file remade so its own steps work. The program file is unchanged. Both patches need redoing.
- **1.1.7 / DLC 0.3.3**: the line a character says when you clear an Adventure stage could run right up to the edge of its speech bubble. In stage 4-1 "I haven't forgotten your fondness for evil plans!" touched the edge (issue #1). I measured that bubble in the emulator and went through every line of its kind, and three of them now break onto two lines. The words are the same. Pictures, voices and the program file are unchanged. Both editions; the base patch needs redoing, the DLC patch doesn't.
- **1.1.6 / DLC 0.3.3**: some Adventure text ran into the page arrow of its speech bubble or past the edge of a mission panel. That was the stage 3-4 bubble "Give me that note. I wanna read it." and the Big Bang panel "(Puyo Puyo vs Puyo Puyo)" from issue #1; I went through every Adventure bubble and every mission panel and fixed the rest of the same kind. Same words, lines break in different places, and a few bubbles are one line taller. Nothing else changed (both editions; the title screen reads ENG 1.1.6). The DLC is unchanged.
- **1.1.5 / DLC 0.3.3**: three line-break fixes, same words: Tee's profile on the Select Character screen, the Puzzle League caption on the Online menu (it ran off the right edge of the screen) and nine Versus winner quotes (a few would be cut off at the edge of the bubble; seen only with a test file, because normal play showed the first group). Nothing else changed (both editions; the title screen reads ENG 1.1.5). The DLC is unchanged.
- **1.1.4 / DLC 0.3.3**: the Tetris combo bar is back to the original "REN" picture, because the "COMBO" from 1.1.3 was covered by the combo number; nothing else changed (both editions; the title screen reads ENG 1.1.4). The DLC is unchanged.
- **1.1.3 / DLC 0.3.3**: the Tetris combo bar and chain notice in English, the replay speed hint strip in English, the Magic School gate sign as a P (pictures, both editions; the title screen reads ENG 1.1.3). The DLC is trimmed to the parts that hold anything (about 12 seconds to start instead of about a minute and a half), EX chapter 8 to 10 lines that ran off their boxes are re-broken, and the Suzuran Jr. High 4 name is smaller. The two LayeredFS zips were re-uploaded on 28 October with about 120 files they had been missing (name plates, the save and replay screens, text); anyone who used one earlier should download it again.
- **1.1.2 / DLC 0.2.11**: over a hundred pictures redrawn from Sega's original Japanese art (menus, two main menu tile previews, Club, internet, replay and results screens, the "Ready" call, the tournament card, a banner, the DLC chapter strips); erased plates, pills and icons restored; lettering matched to the original's style; washed-out textures made exact; a mode-name typo fixed. Both editions, and the title screen now reads ENG 1.1.2.
- **1.1.1 / DLC 0.2.10**: Sega's official English on lines that had kept the earlier fan translation's wording; a second, gentler voice re-level for the base game's story voices; Steam's official art for the Adventure "New!" tag, the Broadcast Station badges, and the DLC stage's shop sign and icon. The Japanese-voice edition gets the text and art fixes too and now shares the same version number.
- **1.1.0 / DLC 0.2.9**: re-leveled quiet battle and DLC voices, and re-imported crackly story voices in one clean pass; LayeredFS now includes the English story voices for the first time.

## Screens worth a second look

- **Later story chapters, and the 1.0.15 bubble fix.** DLC chapters and
  Chapter 1 have been played on a console; later story chapters and whether
  1.0.15's re-broken lines draw correctly are still worth reporting.
- **Screenshots of any Adventure scene.** I've only seen parts of nine scenes from Acts 2 to 7 in an emulator, with
  test copies, so a screenshot of any story scene helps confirm that 1.0.15's line breaks and 1.1.1's re-worded
  lines draw the way they should.
- **Any battle shout, DLC voice line or story voice heard on hardware.** None
  of 1.1.0's or 1.1.1's re-leveled voices have been heard outside this
  project yet.
- **Both Broadcast Station screens.** 1.1.1's new replay badges sit on
  online screens I can't reach offline, so they haven't been seen running yet.
- **1.1.1's new art on a console.** The mission screen's "New!" tag and
  the DLC stage's shop sign and icon were checked in Azahar, not yet on hardware.
- **1.1.9 on a console.** Most useful: the goals on an Adventure mission card, "Ready?" at the
  start of a match, and the Solo and Multiplayer Arcade menus. On those tiles, look for labels that are blurry or still
  Japanese. The top row and the mode name run off the edge of the tile in Sega's original too, so those two are fine.
- **1.1.8 and DLC 0.3.4 on a console.** Most useful: EX chapter 9, scenes 4
  and 7, with the English voices (does each spoken line match the text on screen?), the story lines in EX chapters
  8 to 10, the lessons (does any line leave its white box?), and any picture that looks cut off or off-colour.
- **DLC 0.3.3 on a console.** It installs and EX chapter 10 plays. Not reported yet: EX chapters 8
  and 9, the result quotes after a match and the clear conditions on the level-select screen (they break in new
  places), the "Suzuran Jr. High 4" name plate, installing it over an older DLC, and the Japanese-voice file.
  A photo of any line that runs off its box is useful. If the DLC shows as Failed in Custom Install, that's the
  installer and not your copy: use FBI.
- **1.1.7's stage-clear lines.** After you clear an Adventure stage the character's line should sit inside the white bubble with room to spare on the right (stage 4-1 "I haven't forgotten your fondness for evil plans!" is the one reported, now on two lines). A photo of anything that still touches the edge is useful.
- **1.1.6's Adventure line breaks.** Speech bubbles in Adventure mode: the last word should sit well to the left of the little page arrow, not under it (stage 3-4 "Give me that note. I wanna read it." is the one reported), and the mission panel before a Big Bang or Versus stage should keep all its lines inside the panel. A photo of anything that still touches or passes an edge is useful.
- **1.1.5's line breaks.** The Online menu with the Puzzle League tile highlighted (the caption should sit on three lines inside the screen), the Select Character screen with Tee highlighted (second line of the description well inside the panel), and the Versus winner quotes. A photo of anything that still touches or passes an edge is useful.
- **1.1.4's combo bar, 1.1.3's chain notice, replay hint and gate sign.** The Tetris combo bar ("REN", the original
  picture) next to a two-digit combo number, and the chain notice ("CHAIN!" and "LINES"), haven't come up in a
  match yet, so a photo of a combo in a mixed match is useful. The replay speed hint needs a saved replay. The
  Magic School gate sign was seen as a letter on both pillars in the Staff Roll; battles and cutscenes on that
  stage haven't been seen.
- **1.1.2's redrawn pictures on a console.** The menus (two of them
  tile previews on the main menu), the Club, the internet, replay and results
  screens, the "Ready" call, the tournament card and the DLC chapter strips have been looked at in an emulator only. A label that runs
  past its box, a grid that looks uneven, or a plate or icon that's missing
  is worth a photo.

Places where a fault would show first:

1. Main Menu and My Data: the control group; text injected through the
   game's original font atlases.
2. The **online results screen** (`net_result`): 161 strings through swapped
   atlases; baseline drift would show here.
3. **Club screens**: redrawn textures on every label.
4. **Chapter 0** of Adventure: a prologue the PC version doesn't have.
5. Any **character-select shout**: re-encoded battle voice.
6. **DLC chapter 8**: text, atlases, voices and shop icons all at once.
7. **The Adventure map's mission screen and both Broadcast Station screens**:
   1.1.1's new art.
8. **Any screen with redrawn pictures** (1.1.2): the menus (including
   the main menu's Online and My Data tile previews), Club, internet, replay
   and results screens, the "Ready" call before a match, the tournament card
   and the DLC chapter strips.

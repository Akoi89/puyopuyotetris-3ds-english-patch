# Testing this patch

For anyone playing these builds and reporting back. Spoiler-free.

## What to install, in order

1. **The Japanese base game**: not distributed here. Cartridge or your own dump.
2. **The patched base game**: `PuyoPuyoTetris-Base-xdelta.zip` applied to a
   decrypted dump of your own game (see its README; this route also gives the
   English HOME menu banner), or `PuyoPuyoTetris-EN-voices-patched.cia`
   built from your dump with `tools/build_cia.py` (it replaces the base game,
   same title ID; your save carries over), or on Luma3DS the `luma` folder from
   `PuyoPuyoTetris-LayeredFS.zip`, copied to the root of your SD card.
   For the Japanese-voice edition use the equivalent Japanese-voice xdelta
   zip or LayeredFS zip instead, and in step 4 the Japanese-voice DLC CIA.
   One edition or the other, not both.
3. **The Japanese v1.2.0 update** (`0004000E`, 2.4 MB): code only; installs
   over the patched base safely.
4. **`PuyoPuyoTetris-DLC-patched.cia`**: the translated DLC. Or build the same
   file yourself: `PuyoPuyoTetris-DLC-xdelta.zip` holds an xdelta3 patch for
   your own Japanese DLC dump, with the steps and hashes to check both ends.
   If an older DLC is installed, install this one over it.
   **Use FBI for this file.** The ordinary Custom Install fails on it, because it
   doesn't make all the folders this smaller DLC needs. The file itself is fine.
   [Version 2.1-fork4 of my Custom Install fork](https://github.com/Akoi89/custom-install/releases/tag/v2.1-fork4)
   or later also works.

**Do not use `PuyoPuyoTetris-Update-patched.cia` if you have one.** It was
published for a few hours on 2026-09-04 and withdrawn. This game's code only
ever opens the base game's RomFS (SelfNCCH path type 0) and never the update
RomFS (type 5), so an update title carrying the English files is ignored,
Azahar's log shows it loading the update's romfs and the game then reading
Sega's. Uninstall it and install the official update instead.

## How to tell which build you have

- The title screen logo's pink subtitle strip reads **ENG 1.1.9** at its right
  end on both editions. The HOME menu jingle is the only way to tell which
  edition is running.
- The console lists the base game as version **1.1.9** and the DLC as
  **0.3.4**, on either edition (the fan build and the shipped DLC were
  0.0.0 / 0.1.0).
- **Japanese-voice edition**: same title ID as the English-voice build, so
  install one edition or the other; the HOME menu jingle is the way to tell
  which one you have running. In that edition a voice in Japanese is
  correct, not a bug.

If the stamp is missing, the install did not take.

## If something looks or sounds wrong

Tell me, even if you think it's on the list below. **[Issue #1](../../issues/1)** is the
place. Say which screen, and a photo beats a description. Don't spend time working out
whether I already know. A duplicate costs me nothing and a report somebody talked
themselves out of costs me a bug.

These are the ones I'd most like to hear about, because they're the ways this patch fails:

- **Anything blank.** A menu label, a line of dialogue, a results-screen entry
  that renders as nothing. This is the failure mode of the font-atlas work and
  the one I most want to hear about, say which screen.
- **Text sitting too high or too low in its box, or clipped**, especially on
  the online results screen and the Club screens.
- **A voice that is silent or cut off**: say which character or which DLC scene.
- **Anything that fails to load**: a scene, the DLC shop, a Club screen.
- **Anything at all on real hardware, good or bad.**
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
- **1.1.9 on a console.** It hasn't been on one yet. Most useful: the goals on an Adventure mission card, "Ready?" at the
  start of a match, and the Solo and Multiplayer Arcade menus. On those tiles, look for labels that are blurry or still
  Japanese. The top row and the mode name run off the edge of the tile in Sega's original too, so those two are fine.
- **1.1.8 and DLC 0.3.4 on a console.** They haven't been on one yet. Most useful: EX chapter 9, scenes 4
  and 7, with the English voices (does each spoken line match the text on screen?), the story lines in EX chapters
  8 to 10, the lessons (does any line leave its white box?), and any picture that looks cut off or off-colour.
- **DLC 0.3.3 on a console.** It installs and EX chapter 10 plays. Not reported yet: EX chapters 8
  and 9, the result quotes after a match and the clear conditions on the level-select screen (they break in new
  places), the "Suzuran Jr. High 4" name plate, installing it over an older DLC, and the Japanese-voice file.
  A photo of any line that runs off its box is useful. If the DLC shows as Failed in Custom Install, that's the
  installer and not your copy: use FBI (step 4 above).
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

## Already known

Here for context, not as a filter. Several of these overlap with the list above, so if
you're looking at something and you're not sure which side it falls on, just tell me.

- **A few dozen strings are Japanese on purpose.** The character-entry
  keyboards (the hiragana/katakana/kanji inventories in name entry) and the
  developer tables define what can be typed; they are not translations waiting
  to happen.
- **The DLC stops the game in the Azahar emulator** (one version tried). Installing it crashed Azahar, and
  with the files put in by hand the game stops when you switch to the EX chapters. 0.3.3 does the same.
- **The Stats line reading 0000 /0000 has no labels.** It's wins and matches played.
- **Voices can sound a touch less crisp than on PC.** Every English voice is
  re-encoded from Steam's recordings with a home-grown encoder that's a little
  weaker than Sega's. Pitch and timing are correct.
- **Stylised mode names in the online menus (Fusion, Swap, Party, Big Bang)
  are plain white** where the Japanese had a thick two-tone outline.
- **The HOLD and NEXT labels on the Tetris side of a mixed match look
  clipped at the top.** That's Sega's own art; the PC version shows the same
  clipping.
- **Prefecture buttons in the online rankings are tiny.** Nine-letter names in
  boxes drawn for two kanji.
- **A few labels are wider than the box the original art had for them, and
  some of the small grids use condensed lettering to fit.**
- **Four small rank-suffix pictures, the Japanese mark that follows a rank
  number, are still Japanese** on two replay and league screens.
- **The right-hand column on the tournament screens is text the game builds
  itself, and it may read oddly.**
- **Six other pictures still show Japanese.** One picture holds six small previews from the online menus (league standings, stats, game settings, the EX chapter 8 tile, a replay tile and club info). The others are two rule-settings pictures (Classic, Wins, Margin Time and similar labels; I have not confirmed either is shown in the game), the vertical club sign-up label, and two Puzzle League emblem pictures (faint laurels, and a dark emblem I could not read).
- **Score digits, 1P/2P/COM badges, You/New!/VS/ON/OFF** were already Latin.
- **A few merged/rotated strings on the league result screen are Japanese**:
  the vertical "you lose"/"congratulations" art doesn't split cleanly from
  the artwork around it.
- **Some decorative screenshot thumbnails and the small "New Record" ornament are
  Japanese**, deliberately left as artwork.
- **A faint Puzzle League medal crest stays Japanese.** Sega's own English
  version of that crest read worse once it was fitted here, so the Japanese
  one was kept on purpose.
- **The Slot rule's "N more Puyo" counter is Japanese.** There's no English
  version of that art in Sega's PC release to draw from.
- **A handful of online menu preview cards are Japanese.** They're baked into
  the background art, and Sega's PC release has no matching English scene for
  any of them.
- **Starting a local Multiplayer host and backing out crashed the emulator.**
  The Azahar log ends on an assertion in its local-wireless service
  (nwm_uds.cpp line 864); that is the emulator, not the patch. On real
  hardware this path is untested.

## Where to look first

1. Main Menu and My Data: the control group; text injected through the
   game's original font atlases.
2. The **online results screen** (`net_result`): 161 strings through swapped
   atlases; baseline drift would show here.
3. **Club screens**: redrawn textures on every label.
4. **Chapter 0** of Adventure: hand-written prologue.
5. Any **character-select shout**: re-encoded battle voice.
6. **DLC chapter 8**: text, atlases, voices and shop icons all at once.
7. **The Adventure map's mission screen and both Broadcast Station screens**:
   1.1.1's new art.
8. **Any screen with redrawn pictures** (1.1.2): the menus (including
   the main menu's Online and My Data tile previews), Club, internet, replay
   and results screens, the "Ready" call before a match, the tournament card
   and the DLC chapter strips.

## Testing status

| | |
|---|---|
| Adventure bubble line widths | measured through each scene's own Latin atlas and calibrated to within 2 px against console photographs; every drawn line is at or under 193 px as of 1.0.15; parts of nine scenes from Acts 2 to 7 were seen in an emulator with 1.1.9, and many of the other bubbles haven't been seen running |
| 1.0.14 bubble raises | the Chapter 1 bubble was photographed drawing correctly on a New 3DS XL on 17 September 2026; the shared end-of-chapter script bubble has not been seen running |
| 1.1.1's re-worded lines | the lines that had still carried the earlier fan translation's wording now carry Sega's; rewrapped and, where needed, given a taller bubble the same way as 1.0.15's fix; the opening scene of Chapter 1 played in Azahar on 28 September 2026, and its re-worded first line ("This is not good!") was seen and heard there; most of the other re-worded lines haven't been seen on screen yet |
| Text, base and DLC | verified per font atlas section; **seen in the engine 2026-09-04** on the Options screen, Adventure map, and DLC chapters |
| Font atlas swaps | verified by rendering the shipped text through the shipped atlas; confirmed on-screen where the boot below reached |
| Battle, DLC and story voices | decoded back and compared to source; never heard on hardware. All 37 battle banks are this project's own encode at Sega's 32000 Hz (1,517 waves, verified); the 13 re-imported for 1.0.4 fix a sample-rate mismatch the fan build had left in; 1.1.0 re-levels the quiet battle and DLC voices and re-imports the crackly base-game story voices; 1.1.1 re-levels the base-game story voices a second time, gentler, toward the Japanese level; each pass re-verified byte for byte, but not yet heard outside this project |
| 1.1.1's art (mission "New!" tag, Broadcast Station badges, DLC shop sign and icon) | rendered and reviewed as images; the "New!" tag and the DLC shop sign (stage preview and a live match) seen in Azahar on 28 September 2026; the Broadcast Station badges only as images, since those screens are online |
| Character-select pick lines and title-screen announcer | verified by duration against Steam and I checked them by ear from the decoded clip |
| 1.1.9 | both built base CIAs compared file by file with the 1.1.8 ones: eleven files differ: nine with redrawn pictures or letters, one with the pop-up line, and one with the title screen stamp. The sound files and the program file are identical. I compared the pictures side by side with the originals. In Azahar, 25 and 26 December 2026: both editions start and show ENG 1.1.9, and the redrawn Solo Arcade and Challenge previews are in English and look right. The star goals on four Adventure mission cards (points, a level and a time), the wins line on the Stats screen, "Ready?" in Versus and Swap, and "Game Type" and "Win Condition" on the Adventure map also look right. I saw the Multiplayer picture only through a test copy, by putting it on the Solo Arcade tiles. Parts of the opening scenes of Acts 2 to 7 (only Act 3's as far as its last line) and of three later story scenes also came up on screen in the English-voice edition, with test copies that move a later scene to the start of the story: no line I saw left its bubble. Not seen: the "Act 2" pop-up, the cleaned-up "to Clear" on Tetris mission targets, the Multiplayer Arcade menu itself, the Puzzle League heading, a console |
| 1.1.8 and DLC 0.3.4 | every file in the four built CIAs compared with the 1.1.7 / 0.3.3 ones: only planned files differ, and in the text files only planned lines. The 763 English DLC story voices each matched by waveform to Sega's PC recording of the same line. Edited pictures looked at beside the originals. In Azahar (English-voice edition): menus, all the lessons, and the opening scenes of EX chapters 8 to 10, with the DLC's files laid over Sega's full DLC, because the DLC doesn't run there as released. The four patch zips were unpacked and applied and give the released files; the two LayeredFS zips were compared file by file. Not seen: a console, the changed voices in the game, EX chapter 9 from scene 2 on, the club greetings, the Japanese-voice edition running |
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
| Real hardware | **booted 2026-09-06 (New 3DS) and 2026-09-07 (New 3DS XL, original 3DS)**, a few games played; DLC Adventure chapters played on a New 3DS XL on 14 and 16 September 2026, and Chapter 1 through to its end on 17 September (issue #1); no full story playthrough yet; 1.1.0's re-leveled battle shouts heard in a Versus match in Azahar, not yet on a console; 1.1.1 was booted in Azahar on 28 September 2026 (title screen, a Versus match on the DLC stage, Adventure Act 1); 1.1.2 and 1.1.3 have been checked on an emulator only, not yet on a console; 1.1.6 has run on an Old 3DS (Tee's profile, the stage 3-4 bubble and the Big Bang panel look right there); DLC 0.3.3 is installed on a console and its EX chapter 10 plays |
| Japanese-voice edition | booted in Azahar on 13 September 2026; **confirmed on a New 3DS XL on 14 September 2026** by the player who asked for it; rebuilt alongside every base update through 1.0.15 with the same line-break fix; 1.1.0 did not touch it, so it stayed at 1.0.15 / DLC 0.2.8; 1.1.1's text and art fixes aren't voice files, so it moved to 1.1.1 / DLC 0.2.10; 1.1.2's redrawn pictures aren't either, so it moved with the English-voice build to 1.1.2 / DLC 0.2.11; 1.1.3's pictures aren't voice files either, so it moves to 1.1.3 / DLC 0.2.11, and then to DLC 0.3.3 with the trimmed contents and re-broken lines; none of those four builds of this edition has been booted, in Azahar or on a console (the 1.1.2 and 1.1.3 emulator passes were on the English-voice edition only). 1.1.8 / DLC 0.3.4: built and compared file by file the same way, not started. 1.1.9: started in Azahar on 26 December 2026; the title screen, main menu, Solo Arcade and Challenge menus looked right, the voices were not listened to, and it hasn't been on a console yet |
| File verification | every file is verified byte-for-byte on the way in and back out of the CIA, and all the writers reproduce the game's own files byte-identically |

Full build-by-build history, including every measurement behind these updates, is kept in
BUILD_NOTES.md.

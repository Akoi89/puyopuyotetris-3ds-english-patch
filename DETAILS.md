# Details

This page lists the changes by area, the remaining Japanese and known flaws, and what each tool does. To install the patch, see the [README](README.md#installation).

- [Changes by area](#what-was-done)
- [Remaining Japanese and known flaws](#still-japanese-or-not-quite-right)
- [How it works](#how-it-works)
- [Which numbers you can reproduce](#which-numbers-you-can-reproduce)

## <a name="what-was-done"></a>Changes by area

| Area | What was done |
|---|---|
| Text | 1,411 base strings and 875 DLC strings. Sega's Steam text where it exists; 392 lines were made for the 3DS-only screens (Chapter 0 prologue, Club, SpotPass, errors, shop); Claude drafted them and Gemini reviewed them. 1.1.1 replaced 367 base lines that had still carried the earlier fan translation's wording, typos and wrong numbers included, with Sega's own text for the same lines, rewrapped for the 3DS bubble; 2 bubbles grew a line taller to hold the result. Booted in Azahar on 28 September 2026: the opening story scene played with the new text, the first line confirmed against the game data and the screen captures showing the lines after it; most of the remaining rewritten lines have not been seen running yet. |
| In-battle, select and title-call voices | 24 Japanese character banks replaced from Steam's English recordings, matched by the Japanese takes' durations (zero error); the other 13 banks, already English from the earlier fan translation, are re-imported from Steam too, so all 37 battle banks in the base game (24 standard and 13 alternate) are this project's own encode at Sega's sample rate (`import_fan_banks.py`). Re-levelled for 1.1.0 by `voice_relevel3.py`, one encode per wave from Steam's recording: 1,626 of 1,641 waves re-levelled, 15 kept the 1.0.15 bytes; battle waves within 1 LU of the Japanese take went from 772 to 998 of 1,519, more than 2 LU under from 311 to 59. |
| DLC story voices | 763 of 763 clips as of DLC 0.3.4 (20 of them were one line out of step until then, and three were still Japanese). Re-levelled for 1.1.0 by the same tool: 755 of 760 re-levelled, 5 kept the 0.2.8 bytes; within 1 LU of the Japanese take went from 479 to 538 of 760. |
| Base game story (Adventure) voices | 2,320 of 2,321 MZV streams re-imported from Steam's recording for 1.1.0 (`import_story_voices.py` with `voice_relevel3.py`), each aimed at the Japanese stream's loudness; the English-only MZV_07_01_1_039 has no Japanese take or matching Steam row and keeps its shipped audio. 1.1.1 re-levels the same 2,320 streams a second time, gentler: lines louder than the Japanese take come down to it, and lines quieter rise toward it only as far as a 2% limiting cap allows, so nothing squashes; 1,145 files changed from the 1.1.0 bytes, 1,175 stayed byte-identical; raised lines land at or within 0.1 LU above the Japanese level, and no stream has a clipped run of samples. Not yet heard running. |
| Online UI textures | 1,028 label boxes across the Club, Puzzle League, standby, replay and shop screens, 806 of them redrawn here and 222 using Sega's own sprites. 1.1.1 added Sega's official English for the Adventure mission screen's "New!" tag, the Broadcast Station badges (11) on both places that screen appears, and the DLC stage's shop sign and stage-select icon. Booted in Azahar on 28 September 2026: the mission screen's tag and the DLC stage's shop sign showed correctly; the Broadcast Station screens are online-only and still checked only as rendered images, not confirmed running. |
| Redrawn graphics (1.1.3) | Three more Japanese leftovers redrawn in five archives, both editions. The Tetris combo bar was drawn as "COMBO" in 1.1.3 and is the original "REN" graphic again in 1.1.4 (the game's combo number covered the first two letters) and the chain notice beside it says "CHAIN!" and "LINES". The replay speed hint strip says "Press left/right to adjust playback speed!", in Sega's wording. The Magic School gate sign was the Japanese "pu" character on both pillars, in three background graphics (battles, the small school scene and cutscenes); it is a P now. Checked by reading the graphics back out of the built files, and in Azahar only the title stamp (ENG 1.1.3) and the gate letter in the Staff Roll; the combo bar and the CHAIN!/LINES notice (neither has come up in a match yet), the replay hint, and the gate in battles and cutscenes have not been seen. |
| Redrawn graphics (1.1.2) | 111 graphics redrawn from Sega's original Japanese art: 105 in the base game (33 archives) and 6 on the DLC chapter title strips (6 archives). The earlier English lettering had problems, so plates, pills and icons that an earlier pass had erased are restored, the lettering follows the original's outline, shading and size, text in grids is one consistent size, and some Japanese leftovers are English now. Some textures were slightly washed out or see-through from a 4-bit color rounding that came in with the earlier fan translation, and are exact again. Small wording changes: the wins counter (was "beaten"), "Chain FX" for the Chain Animations option, "chains+" and "colors+" in a rule tip, "RANK" on the club rank pill, "Interstellar Dream" (was "An Interstellar Dream") on a DLC chapter strip, the tournament card's "Wins" / "High Score:" / "Final Score:" (were "beaten" / "Best Record" / "This Run"), and "Big Bang Mode" (was "Bing Bang Mode"). Two main menu tile previews are among the graphics: the Online tile now reads "Must Watch!" and "Choose a replay", and the My Data Options tile shows "Tokyo" for Location. The "Ready" call (a graphic shown before a match) was redrawn after an emulator pass showed its last letter cut off, and shows whole in the second pass. Checked on an emulator only (Azahar, English-voice edition): the "Ready" call in six solo modes (Endless Puyo, Endless Fever, Marathon, Sprint, Tiny Puyo, Ultra), the two tile previews and the Endless Puyo Puyo mode card; not in a versus match. |
| DLC shop icons | 33 redrawn, plus 1.1.1's DLC stage shop sign and icon above. |
| Font atlases | the game pre-renders only the glyphs each screen uses; every screen that gained English got a matching atlas, verified per section |
| Character-select pick lines | all 24 (the fan patch had only 15), matched to Steam's English pick bank by duration |
| Title-screen announcer | the boot call, matched to Steam's title_set_bank by duration across all four takes |
| Boot notice and DLC map plates | re-wrapped/re-fitted into the Japanese texture's own ink window after a first pass cut them off |
| Endless-mode record card | 1.0.3 and later: "Best Record", "This Run" and the "beaten" count redrawn with the gradient plates inpainted. 1.1.2 redraws the same two graphics (the toko archive's num_tournament and pla_tournament entries, which the 1.1.1 image review lists with that "Best Record" / "This Run" / "beaten" lettering) in Sega's own wording and art: "Wins", "High Score:" and "Final Score:". Not yet seen on a live screen. |
| Swap-mode call logos | Sega's official English "Puyo" / "Tetris" logo art, taken from the Steam release's English swap texture (the 3DS texture at 4x) and scaled down into place |
| Official Steam sprites | 222 redrawn labels replaced with Sega's official English sprites matched by text against the Steam release, including the Broadcast Station and Club mode pills with their proper two-tone outlines; plus the 11 Replay Report badge rows, the 15 Puzzle League rank pills, and the Broadcast Station TV logo (Sega's "World Broadcast" mark), none of which the label match had caught. 1.1.1 added the mission-screen "New!" tag, the second set of Broadcast Station badges, and the DLC shop sign and icon, all matched the same way. The mission tag and the DLC shop sign and icon were confirmed on screen in Azahar on 28 September 2026; the Broadcast Station badges are still checked only as rendered images. |
| HOME Menu banner | an English version of the logo by SRKTiberious (2019), made from Sega's artwork, with a 3D shape that follows the English letters. Up to 1.1.9 it was Sega's English logo drawn onto the shape of the Japanese one, which left a white cloud around the letters. This comes only with the patched CIA, since a Luma folder can't change a banner |

The Japanese-voice edition has the same text and graphics. The voice rows don't apply to it.

## <a name="still-japanese-or-not-quite-right"></a>Remaining Japanese and known flaws

Still Japanese:

- **The electronic manual** you open from the HOME Menu.
- **The DLC's alternate battle voices,** for 12 characters. These are still Sega's Japanese recordings in both editions. I found this in the files and haven't checked it in the game.
- **The name entry keyboards,** which hold the hiragana, katakana and kanji you can type, and some developer tables. These are Japanese on purpose.
- **Six other graphics.** One holds six small previews from the online menus (league standings, stats, game settings, the EX chapter 8 tile, a replay tile and club info). Two are rule settings graphics (Classic, Wins, Margin Time and similar labels), and I haven't confirmed that the game shows either. The others are the vertical club sign-up label and two Puzzle League emblems, one with faint laurels and one too dark for me to read.
- **Four small rank graphics,** the Japanese mark that follows a rank number on two replay and league screens.
- **A few vertical or rotated labels on the league result screen,** such as "you lose" and "congratulations". They don't separate cleanly from the artwork around them.
- **A faint Puzzle League medal crest.** Sega's own English version read worse once it was fitted here.
- **The Slot rule's "N more Puyo" counter and a handful of online menu preview cards.** Sega's PC version has no English art for them.
- **Some decorative screenshot thumbnails and the small "New Record" ornament,** left as artwork on purpose.

Not quite right:

- **Voices can sound slightly less crisp than on PC.** Every English voice is re-encoded from the PC recordings, with an encoder a little weaker than Sega's. Pitch and timing are correct.
- **A few labels are wider than the box the original art had,** and some of the small grids use narrow lettering to fit.
- **Prefecture buttons in the online rankings are tiny:** nine-letter names in boxes drawn for two kanji.
- **Mode names in the online menus (Fusion, Swap, Party, Big Bang) are plain white,** where the Japanese had a thick two-tone outline.
- **The right-hand column on the tournament screens** is text the game builds itself, and it may read oddly.
- **HOLD and NEXT look clipped at the top** on the Tetris side of a mixed match. That's Sega's own art, and the PC version shows the same.
- **The top row and the mode name run off the edge of the Arcade preview tiles.** Sega's original does that too.
- **A few long quotes after a match may touch the edge of their box** in EX chapters 8 to 10, and one in chapter 9 needs four lines.
- **The mission panel "Beat Draco Centauros!"** ends closer to the panel edge than I'd like, but inside it.

Outside the game:

- **The DLC fails in the ordinary Custom Install.** Use FBI, or [version 2.1-fork4 of my fork](https://github.com/Akoi89/custom-install/releases/tag/v2.1-fork4) or later.
- **The DLC doesn't work in the Azahar emulator** (one version tried). Installing it crashed Azahar, and with the files put in by hand the game stops when you switch to the EX chapters. The empty parts that this DLC leaves out are the likely cause, since Sega's full DLC is fine there.
- **Starting a local multiplayer game and backing out crashed the emulator.** The log ends inside the emulator's own local wireless code. I haven't tried it on a console.

## How it works

`tools/` holds most of it, GPL-3.0-or-later. The parts worth knowing about:

- `mtx.py`, `narc.py`: the text and archive formats; byte-exact on the
  untouched ROM.
- `dsp.py`, `csar.py`: a DSP-ADPCM encoder (3,944 of 3,950 frames identical
  to Sega's own) and CSTM / CWAV / CWAR / CSAR writers, each byte-identical
  rebuilding the game's files.
- `atlas_fix2.py`, `check_glyphs.py`: the per-section font-atlas rule, the one
  thing everything else depends on.
- `atlas_compact.py`: subsets a swapped-in donor atlas back down to the
  glyphs its section actually uses, so a font fix does not quadruple the
  memory a screen needs to load.
- `labels.py`, `labels2.py`: find text labels on texture atlases, group
  identical ones, and redraw them from `labels_en_*.json` / `labels2_en.json`.
- `survey2.py`, `tex.py`: a full-archive texture survey and a codec for every
  CTPK format plus Sega's COMP container; `comp.py` is the COMP (LZ11 +
  header) codec on its own.
- `record_card.py`, `notice.py`, `prefectures.py`, `dlc_plates.py`,
  `swap_logos.py`: dedicated redraw scripts for the Endless-mode record card,
  the boot notice screen, the Options prefecture list, the DLC map plates,
  and the Swap-mode call logos (those come from Steam's English textures;
  Steam's `*_e.narc` archives hold official English art worth checking before
  drawing anything by hand).
- `steam_sweep.py`, `steam_ocr.ps1`, `steam_text.py`, `steam_manual.py`: sweep
  every Steam English texture against its Japanese twin, OCR the results, and
  match them to this project's texture labels by text (Steam's atlases are
  laid out differently from the 3DS's, so position doesn't work) to pull in
  more of Sega's official English art.
- `import_extra_voices.py`, `import_select_voices.py`, `import_title_set.py`:
  import the launch title calls, the character-select confirm and pick
  lines, and the title-screen announcer from Steam's voice banks.
- `import_story_voices.py`: re-imports the base game's story (Adventure) voice
  streams from Steam's master, on the shipped stream as template.
- `voice_levels.py`: measures peak and RMS in dBFS against Sega's Japanese
  takes.
- `voice_gain_clean.py`: decodes the once-encoded import audio, iterates
  gain and look-ahead limiting in floating point across a small set of
  candidate profiles until the level matches Sega's Japanese take under a
  per-frame noise guard, then encodes DSP-ADPCM a single time per wave or
  stream (`voice_gain.py` and `voice_gain_dlc.py`, an earlier multi-pass
  version, are kept only for reference and are not used anymore). The 1.1.0
  pass re-ran this against every battle, select, title and DLC voice and
  every base-game story stream; a candidate that could not beat the shipped
  bytes on its own terms keeps the shipped bytes exactly.
- `import_fan_banks.py`: re-imports the 13 battle banks the earlier fan
  translation had already made English, at Sega's sample rate, so all 37
  battle banks are this project's own encode.
- `banner_logo.py`: puts SRKTiberious's English logo model into all 12 region slots of the HOME Menu banner. The model itself isn't in this repo.
- `banner_build.py`: the banner up to 1.1.9. It swaps only the Japanese logo slot in the HOME Menu
  banner's shared RGB565 texture for Steam's high-resolution English logo,
  downscaled with Lanczos, keeping Sega's TETRIS art and the rest of the
  texture untouched, then rebuilds the CBMD.
- `banner_cwav.py` (English title call into the banner audio), `exefs_banner.py`: splices the new banner into the ExeFS in place (only
  1,170 bytes of slack), recomputing the file hash and the ExeFS superblock
  hash, instead of rebuilding the CXI.
- `build_cia.py`, `build_dlc_cia.py`: the packages. (`build_update_cia.py`
  builds a structurally valid update-title CIA and is kept for reference; this
  game never reads an update's RomFS, so it is not a delivery route.)

`translations/` holds the English made for this patch (`tr_batch*.json`,
`tr_extra.json`, `labels_en_p*.json`). Fix a line there and rebuild.

1.1.1's line-source fix and its story-voice re-level a second time used analysis
helpers that live in a private work repo rather than in `tools/`; the parts of the pipeline
that ship here (the text and archive formats, the encoders and writers, the atlas rule) are
the same ones used to build the result, but the specific scripts that picked which of the
367 lines to replace and re-ran the loudness match are not published.

The scripts that staged and checked 1.1.2's 111 and 1.1.3's redrawn graphics are working scripts; they are not in `tools/`.

## Which numbers you can reproduce

Nearly every count here can be reproduced with the tools in [`tools/`](tools/). The exceptions:

- The two string totals, 1,411 and 875, came from a count made while the work was going on, so treat them as approximate.
- The voice level tools used from 1.0.8 to 1.1.1 need helper scripts that aren't published.
- `import_story_voices.py` and `voice_relevel3.py`, named above, aren't in `tools/`.
- The scripts that made and checked the graphics redrawn in 1.1.2 and 1.1.3 aren't in `tools/` either.

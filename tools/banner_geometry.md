# 3DS banner geometry fix

The optional [`tools/banner_geometry.py`](banner_geometry.py) tool corrects the Puyo Puyo Tetris HOME Menu banner in a compatible Akoi89 English-patched base CIA. It combines SRKTiberious’s English logo geometry and UV mapping with the original source PNG, stored as RGB8 texture data. It preserves the input banner’s jingle and other regional banners.

## Requirements

- Python 3 and Pillow (`python -m pip install Pillow`)
- 3dstool 1.2.6 or a compatible version
- An unencrypted, locally built or xdelta-patched Puyo Puyo Tetris **base** CIA from your own dump
- The original [SRKTiberious New Banner.zip](https://gbatemp.net/threads/wip-puyo-puyo-tetris-3ds-eng-translation-v0-3dx.536876/post-8636707), containing `banner10.bcmdl` and `USA_EN.png` at the archive root
- Free disk space for a temporary copy of the CIA and the output file

An update, DLC, LayeredFS archive, or encrypted stock CIA is not a supported input. Keep the source ZIP intact. The script checks the model and PNG against the expected SHA-256 hashes.

## Usage

1. Apply the English base-game patch to your own dump, or build the English-patched base CIA locally.
2. Use the resulting decrypted base CIA as `--input` for the banner fix. Choose a new file for `--output`.
3. Use the corrected CIA as your base game. Install the Japanese update and the matching DLC afterward, following the project README.

Run from the repository root. For example, in PowerShell

```powershell
python -m pip install Pillow
python tools/banner_geometry.py --3dstool .\3dstool.exe --source-zip ".\New Banner.zip" --input .\patched.cia --output .\corrected.cia
```

All four arguments are required. `--3dstool` points to the executable, `--source-zip` to the original archive, `--input` to the patched base CIA, and `--output` to a new filename. The output directory must already exist. The script refuses to overwrite an existing file or the input. Use `python tools/banner_geometry.py --help` for the command-line help.

## What changes

- Replaces the USA-English and EUR-English banner models and enables back-face culling for the corrected geometry.
- Keeps the other locale models, fallback banner, and jingle from the input.
- Relocates the icon within existing ExeFS padding if needed, preserving its contents. The script updates the affected ExeFS, NCCH, and TMD SHA-256 hashes and verifies the resulting content.
- Leaves the input CIA untouched and writes a separate output CIA of the same size.

The tool checks for the expected title ID, decrypted content, ExeFS layout, and available padding. Hash checks establish content integrity; modifying the CIA does not restore Nintendo’s digital signatures.

## Troubleshooting

- **Unexpected source model/PNG** — Use the original archive from the linked post. The tool rejects modified or differently packaged assets.
- **Expected unencrypted base content** or **unexpected ExeFS layout** — Check that the input is the decrypted, English-patched base game and has the supported layout. LayeredFS alone cannot change the HOME Menu banner.
- **Invalid hash** — Check the input CIA and rebuild it from your own clean dump and the intended patch before retrying.
- **Insufficient ExeFS padding** — The corrected banner cannot fit in that input’s existing ExeFS space. Use a compatible base build.
- **3dstool fails** — Check the executable path and version and review its console output.
- **Output already exists** — Choose a new output filename. The original CIA is never overwritten.

## Credits

SRKTiberious created the English geometry and UV mapping and supplied the source texture in the linked 2019 banner archive. SEGA owns the original logo artwork. Akoi89’s English translation patch supplies the remaining banner assets, including the jingle. The tool distributes no game, model, texture, or audio data.

#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Optional HOME Menu geometry correction for the English-patched base CIA.

Requires Python 3, Pillow, and 3dstool 1.2.6 (or compatible).
Example:
  python tools/banner_geometry.py --3dstool ./3dstool.exe \
      --source-zip "New Banner.zip" --input patched.cia --output corrected.cia

Use an unencrypted, locally built/xdelta-patched base CIA from your own dump,
not an update, DLC, LayeredFS archive, or a stock encrypted CIA.

Geometry AND the source PNG/UV atlas come from SRKTiberious's May 14, 2019
"New Banner.zip" attachment (banner10.bcmdl and USA_EN.png):
https://gbatemp.net/threads/wip-puyo-puyo-tetris-3ds-eng-translation-v0-3dx.536876/post-8636707
The art depicts Sega's Puyo Puyo Tetris logo; this tool does not claim ownership
of that art or the mesh. Credit SRKTiberious for the English geometry and UVs,
and Sega for the game/logo artwork. The original source PNG is used instead of
the already ETC1A4-compressed texture, so the existing UVs match exactly.
The user's Akoi89-patched CIA supplies all other banner data, including its
unchanged English/Japanese jingle. No model, texture, game or audio bytes are
distributed with this script; supply the original inputs yourself.

Only USA-English and EUR-English region slots are changed. The regional
mesh's back-face culling is enabled (both sides of the geometry remain).
The common/fallback banner and all other locales are kept. The CIA's code,
icon, RomFS, manual and other contents are kept intact; the icon is simply
relocated in existing ExeFS padding. Fails safely if there is insufficient
space or the input format differs from the supported layout.
"""
import argparse
import hashlib
import io
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import zipfile

from PIL import Image


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).digest()


def align(value, multiple):
    return (value + multiple - 1) // multiple * multiple


def u32(data, offset):
    return struct.unpack_from("<I", data, offset)[0]


def put32(data, offset, value):
    struct.pack_into("<I", data, offset, value)


def file_hash(f, start, length):
    f.seek(start)
    digest = hashlib.sha256()
    while length:
        block = f.read(min(length, 4 * 1024 * 1024))
        require(bool(block), "Unexpected EOF while hashing content")
        digest.update(block)
        length -= len(block)
    return digest.digest()


def make_model(source_zip):
    with zipfile.ZipFile(source_zip) as z:
        model = z.read("banner10.bcmdl")
        png = z.read("USA_EN.png")
    require(sha(model).hex() == "20c33f27e4123fa04bb4d93ad16ab8ac3f99516c1a3da46be2dc55c17e3182fd"
            and sha(png).hex() == "518422030de6e6ed520da6fe0c1e7b6895ae74696e40cb19714cdc161f552215",
            "Unexpected source model/PNG; use SRKTiberious's original New Banner.zip")
    # Source CGFX layout: terminal ETC1A4 texture, one MTOB, one image TXOB.
    tx = model.rindex(b"TXOB")
    mt = model.index(b"MTOB")
    im = model.index(b"IMAG")
    start = tx + 0x44 + u32(model, tx + 0x44)
    require(model[:4] == b"CGFX" and u32(model, tx + 0x30) == 13
            and start + u32(model, tx + 0x40) == len(model),
            "Unexpected CGFX image layout")
    with Image.open(io.BytesIO(png)) as image:
        require(image.size == (256, 128) and image.mode == "RGB", "Unexpected atlas format")
        w, h = image.size
        # PICA RGB8: 8x8 Morton-order tiles, BGR bytes. Keep every source pixel.
        texture = bytearray(w * h * 3)
        for y in range(h):
            for x in range(w):
                u, v = x & 7, y & 7
                morton = ((u & 1) | ((v & 1) << 1) | ((u & 2) << 1)
                          | ((v & 2) << 2) | ((u & 4) << 2) | ((v & 4) << 3))
                offset = 3 * (((y // 8) * (w // 8) + x // 8) * 64 + morton)
                r, g, b = image.getpixel((x, y))
                texture[offset:offset + 3] = bytes((b, g, r))
    out = bytearray(model[:start]) + texture
    # Adjust CGFX total and IMAG sizes, then texture metadata.
    for offset, value in ((0xC, len(out)), (im + 4, len(out) - im),
                          (tx + 0x1C, 0x6754), (tx + 0x20, 0x1401),
                          (tx + 0x30, 1), (tx + 0x40, len(texture)),
                          (tx + 0x4C, 24)):
        put32(out, offset, value)
    # GfxFaceCulling.BackFace and matching GPUREG_FACECULLING_CONFIG command.
    require(u32(out, mt + 0x104) == 3 and u32(out, mt + 0x10C) == 0
            and u32(out, mt + 0x110) == 0x10040, "Unexpected material culling layout")
    put32(out, mt + 0x104, 1)
    put32(out, mt + 0x10C, 2)
    return bytes(out)


def build_banner(original, model, tool, directory):
    original_path = directory / "original.bin"
    original_path.write_bytes(original)
    parts = directory / "parts"
    result = directory / "replacement.bin"
    subprocess.run([tool, "-x", "-t", "banner", "-f", str(original_path),
                    "--banner-dir", str(parts)], check=True)
    require((parts / "banner10.bcmdl").is_file() and (parts / "banner1.bcmdl").is_file(),
            "Input banner must have USA-English and EUR-English models")
    (parts / "banner10.bcmdl").write_bytes(model)
    require(model.count(b"USA_EN") == 1, "Unexpected model name")
    (parts / "banner1.bcmdl").write_bytes(model.replace(b"USA_EN", b"EUR_EN"))
    subprocess.run([tool, "-c", "-t", "banner", "-f", str(result),
                    "--banner-dir", str(parts)], check=True)
    verify = directory / "verify"
    subprocess.run([tool, "-x", "-t", "banner", "-f", str(result),
                    "--banner-dir", str(verify)], check=True)
    for path in parts.iterdir():
        if path.suffix != ".cbmd":
            require((verify / path.name).read_bytes() == path.read_bytes(),
                    f"Banner round-trip mismatch: {path.name}")
    return result.read_bytes()


def patch_cia(source, output, source_zip, tool):
    require(source.resolve() != output.resolve() and not output.exists(),
            "Choose a new output filename; will not overwrite any CIA")
    model = make_model(source_zip)
    with tempfile.TemporaryDirectory(prefix="banner-geometry-", dir=output.parent) as scratch:
        scratch = Path(scratch).resolve()
        work_cia = scratch / "patched.cia"
        with source.open("rb") as f:
            header = f.read(0x20)
            content = sum(align(u32(header, i), 64) for i in (0, 8, 12, 16))
            tmd_offset = content - align(u32(header, 16), 64)
            f.seek(tmd_offset)
            tmd = bytearray(f.read(u32(header, 16)))
            require(tmd[:4] == b"\x00\x01\x00\x04", "Unsupported TMD signature type")
            body = 0x140
            table, chunks = body + 0xC4, body + 0x9C4
            require(sha(tmd[table:chunks]) == tmd[body + 0xA4:table], "Invalid TMD info hash")
            count = struct.unpack_from(">H", tmd, body + 0x9E)[0]
            require(count >= 1 and len(tmd) == chunks + count * 48, "Invalid TMD chunk table")
            _, index, kind, size = struct.unpack_from(">IHHQ", tmd, chunks)
            require(index == 0 and kind == 0, "Expected unencrypted base content at index 0")
            require(file_hash(f, content, size) == tmd[chunks + 16:chunks + 48],
                    "Input base content failed SHA-256 verification")
            f.seek(content)
            ncch = bytearray(f.read(512))
            require(ncch[0x100:0x104] == b"NCCH" and ncch[0x18F] & 4
                    and ncch[0x18E] == 0 and u32(ncch, 0x104) * 512 == size,
                    "Expected decrypted NCCH with 512-byte media units")
            # Base title only: 0004000000101200.
            require(struct.unpack_from("<Q", ncch, 0x118)[0] == 0x0004000000101200,
                    "This is not the Puyo Puyo Tetris base title")
            eo, es, eh = struct.unpack_from("<III", ncch, 0x1A0)
            f.seek(content + eo * 512)
            ex = bytearray(f.read(es * 512))
            require(sha(ex[:eh * 512]) == ncch[0x1C0:0x1E0], "Invalid ExeFS hash")
            names = [bytes(ex[i * 16:i * 16 + 8]).rstrip(b"\0") for i in range(10)]
            require(names[:3] == [b".code", b"banner", b"icon"] and not any(names[3:]),
                    "Unexpected ExeFS layout")
            files = []
            for i in range(3):
                off, length = struct.unpack_from("<II", ex, i * 16 + 8)
                value = bytes(ex[512 + off:512 + off + length])
                require(len(value) == length and sha(value) == ex[512-32*(i+1):512-32*i],
                        "Invalid ExeFS file hash")
                files.append((off, value))
        banoff, oldbanner = files[1]
        icooff, icon = files[2]
        require(not any(ex[512 + icooff + len(icon):]), "Unexpected data in ExeFS padding")
        newbanner = build_banner(oldbanner, model, tool, scratch)
        newico = align(banoff + len(newbanner), 512)
        require(512 + newico + len(icon) <= len(ex), "Insufficient ExeFS padding")
        ex[512 + banoff:] = bytes(len(ex) - 512 - banoff)
        ex[512 + banoff:512 + banoff + len(newbanner)] = newbanner
        ex[512 + newico:512 + newico + len(icon)] = icon
        struct.pack_into("<II", ex, 24, banoff, len(newbanner))
        struct.pack_into("<II", ex, 40, newico, len(icon))
        ex[0x1C0:0x1E0] = sha(newbanner)
        ncch[0x1C0:0x1E0] = sha(ex[:eh * 512])
        shutil.copyfile(source, work_cia)
        with work_cia.open("r+b") as f:
            f.seek(content)
            f.write(ncch)
            f.seek(content + eo * 512)
            f.write(ex)
            f.flush()
            tmd[chunks + 16:chunks + 48] = file_hash(f, content, size)
            for i in range(64):
                off = table + i * 36
                index, number = struct.unpack_from(">HH", tmd, off)
                if number:
                    require(index + number <= count, "Invalid content info entry")
                    tmd[off + 4:off + 36] = sha(tmd[chunks + 48*index:chunks + 48*(index+number)])
            tmd[body+0xA4:table] = sha(tmd[table:chunks])
            f.seek(tmd_offset)
            f.write(tmd)
            f.flush()
            f.seek(content + eo*512 + 512 + banoff)
            require(f.read(len(newbanner)) == newbanner, "Injected banner mismatch")
            require(file_hash(f, content, size) == tmd[chunks+16:chunks+48], "Final hash mismatch")
        require(work_cia.stat().st_size == source.stat().st_size, "CIA size changed")
        # Exclusive creation: never replaces an existing output.
        with work_cia.open('rb') as f, output.open('xb') as g:
            shutil.copyfileobj(f, g, 4 * 1024 * 1024)
    print(f"Saved {output}; original CIA unchanged.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--3dstool", required=True, type=Path, dest="tool")
    p.add_argument("--source-zip", required=True, type=Path)
    p.add_argument("--input", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    args = p.parse_args()
    try:
        patch_cia(args.input, args.output, args.source_zip, str(args.tool.resolve(strict=True)))
    except (ValueError, OSError, KeyError, zipfile.BadZipFile, subprocess.CalledProcessError) as exc:
        p.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()

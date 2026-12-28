# -*- coding: utf-8 -*-
"""Put SRKTiberious's English logo model into the game's HOME menu banner (1.1.10).

The older banner_build.py only swapped the texture, so the English lettering sat on the shape of the Japanese logo and had a white
cloud around it. This puts a model with its own shape in all 12 region slots. The shared model (slot 0) and the sound stay as they are.
ok-andy found the fault and the model, and wrote the first version of this fix (pull request 3).

Needs Pillow, comp.py from this folder, and two files that aren't in this repo: banner10.bcmdl and USA_EN.png from
SRKTiberious's "New Banner.zip" (GBAtemp, 14 May 2019).

    python banner_logo.py banner.bin banner10.bcmdl USA_EN.png new_banner.bin

banner.bin is the banner file out of the ExeFS. exefs_banner.py puts the new one back.
"""
import hashlib, re, struct, sys
from PIL import Image
import comp

u32 = lambda d, o: struct.unpack_from('<I', d, o)[0]
ptr = lambda d, o: o + u32(d, o)          # CGFX pointers are relative to themselves


def unpack(b):
    r = comp.lz11_decode(b, 0)
    return bytes(r[0] if isinstance(r, tuple) else r)


def put(m, *pairs):
    for off, val in pairs:
        struct.pack_into('<I', m, off, val)


def english_model(bcmdl, png):
    m = bytearray(open(bcmdl, 'rb').read())
    img = Image.open(png)
    if [hashlib.sha256(open(f, 'rb').read()).hexdigest()[:8] for f in (bcmdl, png)] != ['20c33f27', '51842203']:
        sys.exit('these are not the files from New Banner.zip')

    # texture: RGB565 like Sega's own, stored in 8x8 blocks with the pixels in Morton order
    tx, imag = m.rindex(b'TXOB'), m.index(b'IMAG')
    start = ptr(m, tx + 0x44)
    t = bytearray(256 * 128 * 2)
    for y in range(128):
        for x in range(256):
            u, v = x & 7, y & 7
            mo = (u & 1) | (v & 1) << 1 | (u & 2) << 1 | (v & 2) << 2 | (u & 4) << 2 | (v & 4) << 3
            r, g, b = img.getpixel((x, y))
            struct.pack_into('<H', t, 2 * (((y // 8) * 32 + x // 8) * 64 + mo),
                             round(r * 31 / 255) << 11 | round(g * 63 / 255) << 5 | round(b * 31 / 255))
    m[start:] = t
    put(m, (0xC, len(m)), (imag + 4, len(m) - imag), (tx + 0x1C, 0x6754), (tx + 0x20, 0x8363), (tx + 0x30, 3),
        (tx + 0x40, len(t)), (tx + 0x4C, 16))

    # hide the back faces, with the values Sega's model has
    mt = m.index(b'MTOB')
    put(m, (mt + 0x104, 1), (mt + 0x10C, 2))

    # the model stores every corner of every triangle; keep each different point once
    s = m.index(struct.pack('<I', 0x10000001) + b'SOBJ') + 8
    vb = ptr(m, ptr(m, s + 0x34))
    raw, size = ptr(m, vb + 0x18), u32(m, vb + 0x14)
    faces = ptr(m, ptr(m, ptr(m, ptr(m, s + 0x28)) + 0x10))
    ix = ptr(m, ptr(m, faces + 4))
    at, n = ptr(m, ix + 0xC), u32(m, ix + 8) // 2
    if u32(m, vb + 0x24) != 20 or u32(m, ix) != 0x1403:
        sys.exit('unexpected point or index format')
    seen, order = {}, []
    for k in struct.unpack_from('<%dH' % n, m, at):
        p = bytes(m[raw + 20 * k:raw + 20 * k + 20])
        order.append(seen.setdefault(p, len(seen)))
    pts = b''.join(seen)
    m[raw:raw + size] = pts + bytes(size - len(pts))
    put(m, (vb + 0x14, len(pts)))
    struct.pack_into('<%dH' % n, m, at, *order)
    return bytes(m)


def main(src, bcmdl, png, dst):
    old = open(src, 'rb').read()
    if old[:4] != b'CBMD':
        sys.exit('not a banner file')
    offs, cwav = list(struct.unpack_from('<14I', old, 8)), u32(old, 0x84)
    if offs[13] or not all(offs[:13]):
        sys.exit('expected the shared model and 12 region models')
    ends = sorted(o for o in offs if o) + [cwav]
    part = [old[o:ends[ends.index(o) + 1]] for o in offs[:13]]
    model = english_model(bcmdl, png)
    out = [part[0]]
    for p in part[1:]:
        # each region's model carries the region's name, such as JPN_JP
        name = re.search(rb'(?:JPN|USA|EUR)_[A-Z]{2}(?=\0)', unpack(p)).group()
        out.append(comp.lz11_encode(model.replace(b'USA_EN', name)))
    pos, new, body = 0x88, [], b''
    for p in out:
        new.append(pos)
        body += p
        pos += len(p)
    pad = -pos % 32
    head = bytearray(old[:0x88])
    struct.pack_into('<14I', head, 8, *new, 0)
    put(head, (0x84, pos + pad))
    open(dst, 'wb').write(bytes(head) + body + bytes(pad) + old[cwav:])


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])

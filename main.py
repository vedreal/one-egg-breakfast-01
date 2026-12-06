#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast -- make.fun entry.

Renders a plated cloud egg (one egg whipped into a golden cloud, glossy yolk
in the centre) on sourdough with tomato wedges and herbs, steam rising, on a
warm wooden table. Pure Python standard library only: the PNG is encoded by
hand (zlib + struct) so the entry runs in a bare python3.13 sandbox.

Writes /output/entry.png (1024x1024, well under the 1 MiB gate).
Set OUTPUT_PATH to override the destination for local testing.
"""

import math
import os
import struct
import zlib

W = 1024
H = 1024
OUT = os.environ.get("OUTPUT_PATH", "/output/entry.png")

# ---------------------------------------------------------------- canvas

# rows[y] is a bytearray of 3*W RGB bytes.
rows = [bytearray(W * 3) for _ in range(H)]


def _clamp(v, lo=0, hi=255):
    return lo if v < lo else hi if v > hi else v


def fill_span(y, x0, x1, rgb, alpha=1.0):
    """Fill pixels [x0, x1) on row y with rgb; alpha in (0, 1] blends."""
    if y < 0 or y >= H:
        return
    x0 = max(0, x0)
    x1 = min(W, x1)
    if x0 >= x1:
        return
    row = rows[y]
    r, g, b = rgb
    if alpha >= 1.0:
        chunk = bytes((r, g, b)) * (x1 - x0)
        row[x0 * 3:x1 * 3] = chunk
    else:
        inv = 1.0 - alpha
        for x in range(x0, x1):
            i = x * 3
            row[i] = _clamp(int(r * alpha + row[i] * inv))
            row[i + 1] = _clamp(int(g * alpha + row[i + 1] * inv))
            row[i + 2] = _clamp(int(b * alpha + row[i + 2] * inv))


def disc(cx, cy, r, rgb, alpha=1.0):
    """Filled circle."""
    r = int(r)
    for dy in range(-r, r + 1):
        y = cy + dy
        if y < 0 or y >= H:
            continue
        half = int(math.sqrt(max(0, r * r - dy * dy)))
        fill_span(y, cx - half, cx + half + 1, rgb, alpha)


def ellipse(cx, cy, rx, ry, rgb, alpha=1.0):
    """Filled ellipse."""
    rx = int(rx)
    ry = int(ry)
    for dy in range(-ry, ry + 1):
        y = cy + dy
        if y < 0 or y >= H:
            continue
        t = 1.0 - (dy * dy) / float(ry * ry)
        half = int(rx * math.sqrt(max(0.0, t)))
        fill_span(y, cx - half, cx + half + 1, rgb, alpha)


def parallelogram(y0, y1, x0_top, width, slant, rgb, alpha=1.0):
    """A slanted band: row y spans [x0_top + slant*(y-y0), +width)."""
    for y in range(y0, y1 + 1):
        x0 = int(x0_top + slant * (y - y0))
        fill_span(y, x0, x0 + width, rgb, alpha)


# ---------------------------------------------------------------- background

def paint_table():
    """Warm wooden table: vertical gradient + grain lines + soft top light."""
    top = (74, 52, 33)
    bottom = (43, 29, 17)
    for y in range(H):
        t = y / float(H - 1)
        r = int(top[0] + (bottom[0] - top[0]) * t)
        g = int(top[1] + (bottom[1] - top[1]) * t)
        b = int(top[2] + (bottom[2] - top[2]) * t)
        rows[y][:] = bytes((r, g, b)) * W
    # Soft warm light pooling from the upper left.
    ellipse(330, 170, 560, 400, (112, 80, 44), 0.30)
    ellipse(330, 170, 380, 270, (130, 96, 54), 0.22)
    # Wood grain: long dark streaks with a gentle wobble.
    for k in range(34):
        y = (k * 29 + 13) % H
        wob = int(6 * math.sin(k * 1.7))
        fill_span(y, 0, W, (26, 17, 8), 0.10)
        if k % 3 == 0:
            fill_span(y + 1, wob, W, (26, 17, 8), 0.07)
    # A few darker knots in the wood, away from the plate.
    for (kx, ky, kr) in ((150, 880, 26), (880, 150, 22), (905, 880, 30)):
        ellipse(kx, ky, kr, int(kr * 0.55), (30, 19, 9), 0.35)
        ellipse(kx, ky, int(kr * 0.45), int(kr * 0.25), (22, 13, 6), 0.4)


# ---------------------------------------------------------------- plate

def paint_plate():
    # Soft shadow under the plate.
    ellipse(512, 566, 418, 316, (22, 13, 5), 0.38)
    ellipse(512, 560, 408, 306, (28, 17, 7), 0.30)
    # Plate body with a rim ring.
    ellipse(512, 545, 400, 300, (232, 220, 192))          # rim
    ellipse(512, 545, 362, 264, (251, 246, 232))          # well
    # Gentle depth: the well darkens toward its lower edge.
    ellipse(512, 590, 330, 210, (236, 225, 198), 0.30)
    # A thin crescent of light catching the top of the rim.
    ellipse(512, 537, 392, 292, (255, 253, 244))
    ellipse(512, 545, 390, 290, (232, 220, 192))
    ellipse(512, 545, 362, 264, (251, 246, 232))
    ellipse(512, 590, 330, 210, (236, 225, 198), 0.30)


# ---------------------------------------------------------------- food

def paint_toast():
    """Two golden toast soldiers, lower left of the plate."""
    # Drop shadows give the soldiers thickness, then crust, crumb, and a
    # darker toasted top edge; speckles for the toasted crumb.
    parallelogram(668, 814, 233, 185, 0.5, (60, 38, 14), 0.35)
    parallelogram(660, 806, 225, 185, 0.5, (138, 90, 30))
    parallelogram(665, 801, 233, 169, 0.5, (232, 180, 92))
    parallelogram(672, 794, 242, 151, 0.5, (244, 208, 138))
    parallelogram(672, 686, 242, 151, 0.5, (198, 138, 52), 0.55)
    parallelogram(620, 766, 423, 185, 0.5, (60, 38, 14), 0.35)
    parallelogram(612, 758, 415, 185, 0.5, (138, 90, 30))
    parallelogram(617, 753, 423, 169, 0.5, (232, 180, 92))
    parallelogram(624, 746, 432, 151, 0.5, (244, 208, 138))
    parallelogram(624, 638, 432, 151, 0.5, (198, 138, 52), 0.55)
    for (sx, sy) in ((290, 730), (330, 760), (370, 700), (480, 680),
                     (520, 710), (450, 730), (310, 785), (490, 650)):
        disc(sx, sy, 5, (176, 118, 40), 0.7)


def paint_cloud_egg():
    """The hero: one egg whipped into a golden cloud, glossy yolk centre."""
    # Cloud shadow on the plate first.
    ellipse(585, 585, 210, 62, (214, 196, 160), 0.55)
    # A warm tan silhouette, slightly larger than the cloud, rims the whole
    # mound so the white puffs separate from the white plate. Then each bump
    # gets a darker offset disc so the puffs separate from each other.
    bumps = [
        (470, 520, 95), (540, 470, 112), (620, 450, 106), (690, 490, 96),
        (720, 540, 82), (500, 560, 92), (590, 560, 102), (660, 560, 92),
        (540, 520, 122), (630, 520, 116), (585, 480, 118), (450, 560, 70),
    ]
    for (bx, by, br) in bumps:
        disc(bx, by, br + 12, (219, 196, 158))
    for (bx, by, br) in bumps:
        disc(bx + 8, by + 11, br, (206, 184, 144))
    for (bx, by, br) in bumps:
        disc(bx, by, br, (255, 250, 240))
    # Soft shading low on the cloud so it reads round, not flat.
    ellipse(585, 585, 185, 55, (226, 205, 168), 0.30)
    # Golden toasted peaks straddling the top silhouette of the cloud.
    for (tx, ty, tr) in ((540, 360, 38), (620, 346, 40), (690, 396, 32),
                         (470, 426, 28), (720, 460, 24)):
        ellipse(tx, ty, tr, int(tr * 0.5), (198, 140, 72), 0.75)
    # Warm glow seating the yolk on the cloud.
    ellipse(585, 505, 96, 88, (248, 196, 110), 0.35)
    # Yolk: concentric rings, deep orange rim to glowing centre.
    yc = (585, 492)
    for r, col in ((82, (201, 111, 4)), (78, (222, 134, 10)),
                   (70, (240, 158, 24)), (58, (247, 183, 51)),
                   (42, (252, 205, 92)), (26, (255, 222, 128))):
        disc(yc[0], yc[1], r, col)
    # Gloss: bright specular highlight, upper left of the yolk.
    ellipse(552, 456, 24, 14, (255, 243, 196), 0.9)
    ellipse(560, 462, 10, 6, (255, 250, 220), 0.9)
    # A thin darker crescent low on the yolk for roundness.
    ellipse(585, 540, 62, 18, (214, 122, 8), 0.35)


def paint_tomato():
    """Two tomato wedges on the right of the plate."""
    for (tx, ty, rx, ry) in ((768, 648, 72, 46), (812, 712, 60, 40)):
        ellipse(tx, ty, rx, ry, (178, 50, 38))
        ellipse(tx, ty - 3, int(rx * 0.78), int(ry * 0.7), (217, 79, 61))
        ellipse(tx, ty - 3, int(rx * 0.5), int(ry * 0.42), (232, 110, 84))
        for (sx, sy) in ((-18, -6), (14, 2), (0, 8)):
            disc(tx + sx, ty + sy, 4, (242, 193, 78), 0.85)


def paint_herbs():
    """Herb leaves clustered by the tomato and the toast, plus chopped bits."""
    leaves = [(700, 610, 16, 7), (745, 690, 15, 7), (660, 640, 15, 6),
              (480, 700, 14, 6), (560, 720, 14, 6), (690, 590, 13, 6),
              (350, 690, 14, 6), (760, 745, 14, 6)]
    for (lx, ly, lr, sr) in leaves:
        ellipse(lx, ly, lr, sr, (62, 125, 44))
        ellipse(lx - 2, ly - 1, int(lr * 0.6), int(sr * 0.6), (87, 160, 71))
    for (gx, gy) in ((745, 655), (770, 745), (700, 745), (350, 690),
                     (480, 760), (560, 770)):
        disc(gx, gy, 4, (87, 160, 71))


def paint_steam():
    """Three wisps of steam rising off the hot cloud egg."""
    for phase, cx in ((0.0, 500), (2.1, 585), (4.2, 668)):
        for step in range(44):
            t = step / 43.0
            y = int(345 - t * 165)
            x = int(cx + 12 * math.sin(t * 4.0 + phase) + 6 * t)
            r = int(11 + 10 * t)
            disc(x, y, r, (245, 234, 208), 0.055 + 0.03 * (1 - t))


# ---------------------------------------------------------------- caption

# 5x7 bitmap glyphs, rows as 5-char strings ('#' = ink).
GLYPHS = {
    'A': ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'D': ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    'K': ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'N': ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    'O': ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'R': ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'Y': ("10001", "10001", "10001", "01110", "00100", "00100", "00100"),
    ',': ("00000", "00000", "00000", "00000", "00000", "01100", "01000"),
    ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
}


def draw_text(text, x0, y0, scale, rgb):
    """Draw text with the 5x7 bitmap font, scaled by `scale`."""
    x = x0
    for ch in text:
        glyph = GLYPHS.get(ch, GLYPHS[' '])
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == '1':
                    for dy in range(scale):
                        fill_span(y0 + gy * scale + dy,
                                  x + gx * scale,
                                  x + (gx + 1) * scale, rgb)
        x += 6 * scale


def paint_caption():
    text = "ONE EGG, ONE LEGENDARY BREAKFAST"
    scale = 3
    width = len(text) * 6 * scale - scale
    x0 = (W - width) // 2
    y0 = 918
    # Thin gold rule above the caption.
    fill_span(902, (W - 220) // 2, (W + 220) // 2, (201, 162, 39))
    fill_span(903, (W - 220) // 2, (W + 220) // 2, (201, 162, 39))
    # Drop shadow, then the cream caption.
    draw_text(text, x0 + 2, y0 + 2, scale, (24, 15, 6))
    draw_text(text, x0, y0, scale, (243, 230, 194))


# ---------------------------------------------------------------- PNG encode

def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)  # filter: none
        raw.extend(rows[y])
    compressed = zlib.compress(bytes(raw), 6)

    def chunk(ctype, data):
        out = struct.pack(">I", len(data)) + ctype + data
        out += struct.pack(">I", zlib.crc32(ctype + data) & 0xFFFFFFFF)
        return out

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", compressed)
    png += chunk(b"IEND", b"")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


def main():
    paint_table()
    paint_plate()
    paint_toast()
    paint_cloud_egg()
    paint_tomato()
    paint_herbs()
    paint_steam()
    paint_caption()
    size = write_png(OUT)
    print("wrote %s (%d bytes, %dx%d)" % (OUT, size, W, H))


if __name__ == "__main__":
    main()

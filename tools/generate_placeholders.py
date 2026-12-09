#!/usr/bin/env python3
"""Generates ORIGINAL placeholder textures (no third-party art). Needs Pillow: pip install pillow
Run from the project root: python3 tools/generate_placeholders.py
Replace the output files with real art whenever it exists."""
import os, random
from PIL import Image, ImageDraw

OUT = "src/main/resources/assets/narutoto_expansion/textures"
BEASTS = {  # key: (main color, accent color) -- keep in sync with BeastType
    "shukaku": (0xC9A35B, 0x7A5C2E), "matatabi": (0x4C7FC9, 0x1D2F6B), "isobu": (0x6C8E7E, 0x2C4A3E),
    "son_goku": (0xC4452F, 0x6B1D12), "kokuo": (0xE8E4DA, 0x8A857A), "saiken": (0x8FB7D9, 0x3F6E96),
    "chomei": (0x6FAE4F, 0x2F5B1C), "gyuki": (0xB9783A, 0x5E3512),
}
rgb = lambda c: ((c >> 16) & 255, (c >> 8) & 255, c & 255)

def beast(key, main, accent):
    rnd = random.Random(key)
    img = Image.new("RGBA", (64, 80), rgb(main) + (255,))
    d = ImageDraw.Draw(img)
    for _ in range(90):  # fur speckles
        x, y = rnd.randrange(64), rnd.randrange(80)
        d.point((x, y), fill=rgb(accent) + (255,))
    for y in range(0, 80, 8):  # stripes
        d.line([(0, y), (63, y)], fill=rgb(accent) + (255,))
    d.rectangle([0, 50, 20, 54], fill=(20, 20, 20, 255))  # snout
    d.rectangle([0, 32, 8, 36], fill=(250, 220, 40, 255))  # eye zone on head UV
    img.save(f"{OUT}/entity/{key}.png")

def bijuudama():
    size = 64
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    px = img.load()
    c = (size - 1) / 2
    for y in range(size):
        for x in range(size):
            r = ((x - c) ** 2 + (y - c) ** 2) ** 0.5 / c
            if r <= 1.0:
                a = int(255 * (1 - r) ** 0.6)
                v = 255 if r < 0.45 else 235
                px[x, y] = (v, v, v, max(a, 40) if r < 0.9 else a)
    img.save(f"{OUT}/entity/bijuudama.png")

def tag():
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([3, 1, 12, 14], fill=(238, 228, 196, 255), outline=(120, 100, 60, 255))
    d.ellipse([5, 4, 10, 9], outline=(190, 30, 30, 255))
    d.line([(7, 4), (7, 11)], fill=(190, 30, 30, 255))
    d.line([(5, 11), (10, 11)], fill=(190, 30, 30, 255))
    img.save(f"{OUT}/item/sealing_tag.png")

os.makedirs(f"{OUT}/entity", exist_ok=True)
os.makedirs(f"{OUT}/item", exist_ok=True)
for k, (m, a) in BEASTS.items():
    beast(k, m, a)
bijuudama()
tag()
print("textures generated in", OUT)

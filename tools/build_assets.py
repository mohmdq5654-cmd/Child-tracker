"""Build the pixel illustrations in assets/icons/.

Every image in this project is drawn here, from scratch, with Pillow. Nothing
is downloaded, so there is no third-party licence to track: the art is original
and released with the project (see CREDITS.md).

Run:  python tools/build_assets.py
Output: assets/icons/<name>.png  (64x64, nearest-neighbour upscale of a 16x16
        drawing, so the edges stay hard and pixel-like)
"""

from __future__ import annotations

import os

from PIL import Image, ImageDraw

SIZE = 16
SCALE = 4
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "icons")

INK = (40, 44, 52)
WHITE = (255, 255, 255)
SKIN = (232, 190, 156)
GREEN = (86, 160, 90)
DARK_GREEN = (54, 112, 60)
ORANGE = (232, 145, 58)
RED = (206, 78, 70)
YELLOW = (240, 200, 90)
BLUE = (86, 140, 196)
LIGHT_BLUE = (150, 196, 226)
BROWN = (150, 106, 70)
CREAM = (247, 240, 222)
PINK = (226, 140, 160)
GREY = (150, 156, 166)


def canvas():
    img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def draw_hug(d):
    d.ellipse((2, 4, 9, 11), fill=SKIN, outline=INK)
    d.ellipse((6, 4, 13, 11), fill=SKIN, outline=INK)
    d.line((8, 3, 8, 12), fill=INK)


def draw_chat(d):
    d.rounded_rectangle((2, 3, 13, 10), radius=2, fill=WHITE, outline=INK)
    d.polygon([(5, 10), (5, 14), (9, 10)], fill=WHITE, outline=INK)
    for x in (5, 8, 11):
        d.point((x, 6), fill=INK)


def draw_mirror(d):
    d.ellipse((3, 1, 12, 10), fill=LIGHT_BLUE, outline=INK)
    d.ellipse((5, 3, 8, 6), fill=WHITE)
    d.line((7, 10, 7, 14), fill=BROWN, width=2)
    d.line((4, 14, 10, 14), fill=INK)


def draw_walk(d):
    d.ellipse((6, 1, 9, 4), fill=SKIN, outline=INK)
    d.line((7, 4, 7, 9), fill=INK, width=2)
    d.line((7, 9, 4, 14), fill=INK, width=2)
    d.line((7, 9, 11, 14), fill=INK, width=2)
    d.line((7, 6, 3, 8), fill=INK, width=2)
    d.line((7, 6, 11, 4), fill=INK, width=2)


def draw_music(d):
    d.line((5, 3, 5, 12), fill=INK, width=2)
    d.line((12, 2, 12, 10), fill=INK, width=2)
    d.line((5, 3, 12, 2), fill=INK, width=2)
    d.ellipse((2, 10, 6, 14), fill=INK)
    d.ellipse((9, 8, 13, 12), fill=INK)


def draw_crayon(d):
    d.polygon([(3, 12), (5, 3), (9, 3), (11, 12)], fill=ORANGE, outline=INK)
    d.polygon([(5, 3), (7, 0), (9, 3)], fill=RED, outline=INK)
    d.line((4, 10, 10, 10), fill=INK)


def draw_ball(d):
    d.ellipse((2, 2, 13, 13), fill=WHITE, outline=INK)
    d.arc((2, 2, 13, 13), 200, 340, fill=INK)
    d.line((2, 8, 13, 8), fill=INK)
    d.line((7, 2, 7, 13), fill=INK)


def draw_blocks(d):
    d.rectangle((1, 8, 7, 14), fill=BLUE, outline=INK)
    d.rectangle((8, 8, 14, 14), fill=ORANGE, outline=INK)
    d.rectangle((4, 2, 10, 7), fill=YELLOW, outline=INK)


def draw_peekaboo(d):
    d.ellipse((3, 3, 12, 12), fill=SKIN, outline=INK)
    d.rectangle((3, 2, 12, 6), fill=WHITE, outline=INK)
    d.point((6, 8), fill=INK)
    d.point((9, 8), fill=INK)
    d.arc((6, 8, 10, 11), 20, 160, fill=INK)


def draw_book(d):
    d.rectangle((1, 3, 7, 13), fill=CREAM, outline=INK)
    d.rectangle((8, 3, 14, 13), fill=CREAM, outline=INK)
    d.line((7, 3, 7, 13), fill=INK, width=2)
    for y in (6, 8, 10):
        d.line((3, y, 6, y), fill=GREY)
        d.line((10, y, 13, y), fill=GREY)


def draw_star(d):
    d.polygon([(8, 1), (10, 6), (15, 6), (11, 9), (12, 14), (8, 11), (4, 14), (5, 9), (1, 6), (6, 6)],
              fill=YELLOW, outline=INK)


def draw_bottle(d):
    d.rectangle((5, 5, 11, 15), fill=WHITE, outline=INK)
    d.rectangle((6, 2, 10, 5), fill=LIGHT_BLUE, outline=INK)
    d.ellipse((6, 0, 10, 3), fill=ORANGE, outline=INK)
    d.line((5, 8, 11, 8), fill=GREY)


def draw_bowl(d):
    d.chord((1, 5, 15, 15), 0, 180, fill=BLUE, outline=INK)
    d.ellipse((1, 4, 15, 8), fill=CREAM, outline=INK)
    d.ellipse((5, 3, 8, 6), fill=GREEN)
    d.ellipse((8, 3, 11, 6), fill=ORANGE)


def draw_moon(d):
    d.ellipse((3, 1, 13, 13), fill=YELLOW, outline=INK)
    d.ellipse((7, 0, 16, 10), fill=(0, 0, 0, 0))


def draw_water(d):
    d.polygon([(8, 1), (3, 9), (13, 9)], fill=LIGHT_BLUE, outline=INK)
    d.ellipse((3, 6, 13, 14), fill=LIGHT_BLUE, outline=INK)
    d.ellipse((6, 8, 8, 11), fill=WHITE)


def draw_veg(d):
    d.polygon([(6, 2), (10, 2), (13, 13), (3, 13)], fill=ORANGE, outline=INK)
    d.line((5, 5, 6, 10), fill=WHITE)
    d.line((9, 5, 8, 9), fill=WHITE)
    d.line((10, 1, 12, 0), fill=GREEN, width=2)


def draw_grain(d):
    d.ellipse((2, 7, 14, 13), fill=CREAM, outline=INK)
    d.ellipse((4, 6, 12, 10), fill=WHITE, outline=INK)
    for x in (5, 8, 11):
        d.line((x, 2, x, 6), fill=YELLOW, width=1)
        d.point((x - 1, 3), fill=YELLOW)
        d.point((x + 1, 4), fill=YELLOW)


def draw_fruit(d):
    d.ellipse((2, 4, 12, 14), fill=RED, outline=INK)
    d.ellipse((6, 3, 14, 12), fill=ORANGE, outline=INK)
    d.line((9, 3, 10, 1), fill=BROWN, width=1)
    d.ellipse((10, 0, 13, 3), fill=GREEN)


def draw_dairy(d):
    d.polygon([(3, 5), (13, 5), (12, 15), (4, 15)], fill=WHITE, outline=INK)
    d.rectangle((5, 1, 11, 5), fill=BLUE, outline=INK)
    d.line((6, 8, 10, 8), fill=GREY)


def draw_protein(d):
    d.ellipse((2, 5, 13, 13), fill=BROWN, outline=INK)
    d.ellipse((6, 7, 9, 11), fill=CREAM)
    d.line((1, 13, 15, 13), fill=INK, width=2)


def draw_egg(d):
    d.ellipse((3, 1, 12, 13), fill=CREAM, outline=INK)
    d.ellipse((6, 5, 9, 9), fill=YELLOW)


def draw_bread(d):
    d.rounded_rectangle((1, 6, 14, 13), radius=3, fill=(214, 170, 110), outline=INK)
    d.line((3, 9, 12, 9), fill=CREAM)
    d.line((3, 11, 12, 11), fill=CREAM)


def draw_cup(d):
    d.polygon([(4, 4), (12, 4), (11, 14), (5, 14)], fill=WHITE, outline=INK)
    d.arc((10, 5, 15, 11), 270, 90, fill=INK)
    d.line((4, 7, 12, 7), fill=BLUE)


def draw_bath(d):
    d.rounded_rectangle((1, 6, 14, 13), radius=3, fill=WHITE, outline=INK)
    d.line((3, 6, 3, 3), fill=BLUE, width=1)
    d.line((7, 6, 7, 2), fill=BLUE, width=1)
    d.line((11, 6, 11, 3), fill=BLUE, width=1)
    d.ellipse((4, 8, 7, 10), fill=LIGHT_BLUE)


def draw_clock(d):
    d.ellipse((2, 2, 13, 13), fill=WHITE, outline=INK)
    d.line((8, 8, 8, 4), fill=INK)
    d.line((8, 8, 11, 9), fill=INK)


def draw_heart(d):
    d.ellipse((2, 3, 8, 9), fill=PINK, outline=INK)
    d.ellipse((7, 3, 13, 9), fill=PINK, outline=INK)
    d.polygon([(2, 6), (13, 6), (8, 14)], fill=PINK, outline=INK)


def draw_bulb(d):
    d.ellipse((3, 1, 12, 10), fill=YELLOW, outline=INK)
    d.rectangle((6, 10, 9, 13), fill=GREY, outline=INK)
    d.line((6, 13, 9, 13), fill=INK)


DRAW = {
    "hug": draw_hug,
    "chat": draw_chat,
    "mirror": draw_mirror,
    "walk": draw_walk,
    "music": draw_music,
    "crayon": draw_crayon,
    "ball": draw_ball,
    "blocks": draw_blocks,
    "peekaboo": draw_peekaboo,
    "book": draw_book,
    "star": draw_star,
    "bottle": draw_bottle,
    "bowl": draw_bowl,
    "moon": draw_moon,
    "water": draw_water,
    "veg": draw_veg,
    "grain": draw_grain,
    "fruit": draw_fruit,
    "dairy": draw_dairy,
    "protein": draw_protein,
    "egg": draw_egg,
    "bread": draw_bread,
    "cup": draw_cup,
    "bath": draw_bath,
    "clock": draw_clock,
    "heart": draw_heart,
    "bulb": draw_bulb,
}


def build() -> list[str]:
    os.makedirs(OUT, exist_ok=True)
    written = []
    for name, fn in DRAW.items():
        img, d = canvas()
        fn(d)
        big = img.resize((SIZE * SCALE, SIZE * SCALE), Image.NEAREST)
        path = os.path.join(OUT, f"{name}.png")
        big.save(path)
        written.append(path)
    return written


if __name__ == "__main__":
    files = build()
    print(f"wrote {len(files)} icons to {OUT}")

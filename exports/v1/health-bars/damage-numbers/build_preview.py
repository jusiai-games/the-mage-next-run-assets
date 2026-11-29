import argparse
import json
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
V1 = HERE.parents[1]
DATA = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
TIMING = DATA["timing"]
SAMPLES = (7, 42, 120, 9058)
BACKGROUND = "#171C26"


def load(relative):
    with Image.open(V1 / relative) as image:
        return image.convert("RGBA")


def enlarge(image, factor):
    return image.resize((image.width * factor, image.height * factor), Image.Resampling.NEAREST)


def ink(value):
    width, _ = DATA["glyphSizePx"]
    dots = {
        (index * DATA["advancePx"] + x, y)
        for index, glyph in enumerate(value)
        for y, row in enumerate(DATA["glyphs"][glyph])
        for x in range(width)
        if row & (1 << (width - x - 1))
    }
    outline = {(x + dx, y + dy) for x, y in dots for dx, dy in DATA["outline"]["offsetsPx"]}
    left = min(x for x, _ in outline)
    top = min(y for _, y in outline)
    right = max(x for x, _ in outline)
    bottom = max(y for _, y in outline)
    image = Image.new("RGBA", (right - left + 1, bottom - top + 1))
    border_color = ImageColor.getcolor(DATA["outline"]["color"], "RGBA")
    row_colors = [ImageColor.getcolor(color, "RGBA") for color in DATA["fillColorsByRow"]]
    for x, y in outline:
        image.putpixel((x - left, y - top), border_color)
    for x, y in dots:
        image.putpixel((x - left, y - top), row_colors[y])
    return image


def scene_base():
    layout = json.loads((V1 / "meadow-wave-mobile/detailed/manifest.json").read_text(encoding="utf-8"))
    health = json.loads((V1 / "health-bars/manifest.json").read_text(encoding="utf-8"))
    image = Image.new("RGBA", tuple(layout["viewport_px"]))
    for layer in layout["layers"]:
        image.alpha_composite(load("meadow-wave-mobile/detailed/stage-01/" + layer["file"]), tuple(layer["origin_px"]))
    wizard_x, wizard_y = layout["wizard_feet_px"]
    image.alpha_composite(load("wizard/idle/hood_staff_idle.png").crop((0, 0, 32, 32)), (wizard_x - 16, wizard_y - 28))
    slime = load("meadow-slime/idle/slime32_idle.png").crop((0, 0, 32, 32))
    image.alpha_composite(slime.resize((24, 24), Image.Resampling.NEAREST), (56, 132))
    dx, dy = health["barTopLeftFromFeetPx"]["wizard"]
    return image, (wizard_x + dx, wizard_y + dy), health["timing"]


BASE, BAR_ORIGIN, BAR_TIMING = scene_base()
BAR = load("health-bars/hp-frame.png")
FILL = load("health-bars/wizard-fill.png")
CHIP = load("health-bars/hp-chip.png")
CROP = (0, 78, 89, 158)


def rise_at(age):
    keys = TIMING["riseKeysMsPx"]
    for (start, low), (end, high) in zip(keys, keys[1:]):
        if start <= age <= end:
            return round(low + (high - low) * (age - start) / (end - start))
    return keys[-1][1]


def battle(number, age):
    image = BASE.copy()
    bar_x, bar_y = BAR_ORIGIN
    image.alpha_composite(BAR, BAR_ORIGIN)
    fill_xy = bar_x + 1, bar_y + 2
    if age >= 0:
        drain = (age - BAR_TIMING["chipHoldMs"]) / BAR_TIMING["chipDrainMs"]
        remaining = round(19 - 7 * min(1, max(0, drain)))
        image.alpha_composite(CHIP.crop((0, 0, remaining, 2)), fill_xy)
    image.alpha_composite(FILL.crop((0, 0, 19 if age < 0 else 12, 2)), fill_xy)
    if 0 <= age < TIMING["durationMs"]:
        top_y = bar_y + DATA["placement"]["textVisibleBoundsCenterOffsetPx"][1] - rise_at(age)
        left = max(0, min(image.width - number.width, bar_x + BAR.width // 2 - number.width // 2))
        if age > TIMING["fadeStartMs"]:
            opacity = (TIMING["durationMs"] - age) / (TIMING["durationMs"] - TIMING["fadeStartMs"])
            number = number.copy()
            number.putalpha(number.getchannel("A").point(lambda alpha: round(alpha * opacity)))
        image.alpha_composite(number, (left, top_y - number.height // 2))
        sparks = DATA["sparks"]
        if age < sparks["endMs"]:
            frame = max(i for i, start in enumerate(sparks["frameStartMs"]) if start <= age)
            lx, ly = sparks["leftOffsetsPx"][frame]
            points = [(left + lx, top_y + ly)]
            points.extend((left + number.width + dx, top_y + dy) for dx, dy in sparks["rightOffsetsPx"][frame])
            ImageDraw.Draw(image).point(points, fill=sparks["color"])
    return image.crop(CROP).convert("RGB")


def font(size, bold=False):
    filename = "malgunbd.ttf" if bold else "malgun.ttf"
    return ImageFont.truetype(str(Path("C:/Windows/Fonts") / filename), size)


def board(age, glyph_row):
    canvas = Image.new("RGB", (1140, 496 if glyph_row else 364), BACKGROUND)
    draw = ImageDraw.Draw(canvas)
    draw.text((24, 17), "피격 피해 숫자", font=font(31, True), fill="#F5E9DC")
    draw.text((26, 63), "코랄색  /  수직 상승 17px  /  600ms", font=font(16), fill="#BAC4D2")
    for index, amount in enumerate(SAMPLES):
        value = f"−{amount}"
        x = 24 + index * 275
        canvas.paste(enlarge(battle(ink(value), age), 3), (x, 94))
        draw.text((x + 134, 342), f"-{amount}", font=font(16), fill="#F5E9DC", anchor="mm")
    if glyph_row:
        draw.line((24, 371, 1115, 371), fill="#404B5B")
        for index, glyph in enumerate("0123456789−"):
            x = 24 + index * 100
            draw.rounded_rectangle((x, 393, x + 90, 472), radius=8, fill="#252E3A")
            rendered = enlarge(ink(glyph), 6)
            canvas.paste(rendered, (x + 45 - rendered.width // 2, 432 - rendered.height // 2), rendered)
    return canvas


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    output = parser.parse_args().output
    output.mkdir(parents=True, exist_ok=True)
    board(80, glyph_row=True).save(output / "digits-preview.png")
    ages = [-1, *range(0, 641, 40)]
    frames = [board(age, glyph_row=False) for age in ages]
    frames[0].save(
        output / "rise-preview.gif", save_all=True, append_images=frames[1:],
        duration=[350] + [40] * (len(frames) - 2) + [550], loop=0, optimize=True,
    )


if __name__ == "__main__":
    main()

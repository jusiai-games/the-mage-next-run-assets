"""머리 위 체력바 PNG, 매니페스트, 미리보기를 만든다.

실행: py exports/v1/health-bars/build.py
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
V1 = HERE.parent
NEAREST = Image.Resampling.NEAREST

W, H = 24, 6
INNER = (1, 2, 22, 2)
HEAD_GAP = 2
SHIELD_OFFSET = (0, -H - 2)

OUTLINE = "#211E2F"
TRACK = "#353245"
FILLS = {
    "monster": ("#FB9781", "#D75A54"),
    "wizard": ("#94E6BC", "#48BB9A"),
    "shield": ("#F2C7F5", "#B88DDF"),
}
CHIP = ("#FFDFB2", "#C78360")
SHIELD_CHIP = ("#FFF0DD", "#CC9CBB")
FILES = {
    "monster": {"frame": "hp-frame.png", "fill": "hp-fill.png", "chip": "hp-chip.png"},
    "wizard": {"frame": "hp-frame.png", "fill": "wizard-fill.png", "chip": "hp-chip.png"},
    "shield": {"frame": "hp-frame.png", "fill": "shield-fill.png", "chip": "shield-chip.png"},
}


def frame():
    image = Image.new("RGBA", (W, H))
    draw = ImageDraw.Draw(image)
    draw.rectangle((1, 0, W - 2, H - 1), fill=OUTLINE)
    draw.rectangle((0, 1, W - 1, H - 2), fill=OUTLINE)
    x, y, w, h = INNER
    draw.rectangle((x, y, x + w - 1, y + h - 1), fill=TRACK)
    return image


def strip(colors, glint=False):
    _, _, w, h = INNER
    image = Image.new("RGBA", (w, h))
    draw = ImageDraw.Draw(image)
    for row, color in enumerate(colors):
        draw.line((0, row, w - 1, row), fill=color)
    if glint:
        for column in range(1, w, 4):
            draw.point((column, 1), fill=colors[0])
    return image


def composed(fill, chip, amount, previous=0):
    image = frame()
    x, y, w, h = INNER
    for texture, fraction in ((chip, previous), (fill, amount)):
        if fraction > 0:
            width = max(1, round(w * fraction))
            image.alpha_composite(texture.crop((0, 0, width, h)), (x, y))
    return image


def first_frame(path, cell=32):
    with Image.open(path) as sheet:
        return sheet.convert("RGBA").crop((0, 0, cell, cell))


def anchor(sprite, pivot=(16, 28)):
    top = sprite.getbbox()[1]
    return [-W // 2, top - pivot[1] - HEAD_GAP - H]


def preview(wizard, slime, slime_pivot, offsets, assets, layout):
    detailed = V1 / "meadow-wave-mobile/detailed"
    scene = Image.new("RGBA", (160, 224))
    for layer in layout["layers"]:
        with Image.open(detailed / "stage-01" / layer["file"]) as image:
            scene.alpha_composite(image.convert("RGBA"), tuple(layer["origin_px"]))

    wx, wy = layout["wizard_feet_px"]
    sx, sy = layout["slime_presentation"]["preview_feet_px"]
    scene.alpha_composite(wizard, (wx - 16, wy - 28))
    scene.alpha_composite(slime, (sx - slime_pivot[0], sy - slime_pivot[1]))
    aura = first_frame(V1 / "spell-effects/spritesheets/arcane/magic-shield.png", 44)
    scene.alpha_composite(aura, (wx - 22, wy - 36))

    dx, dy = offsets["wizard"]
    wizard_bar = (wx + dx, wy + dy)
    dx, dy = offsets["slimeMobile"]
    monster_bar = (sx + dx, sy + dy)
    shield_bar = (wizard_bar[0] + SHIELD_OFFSET[0], wizard_bar[1] + SHIELD_OFFSET[1])
    scene.alpha_composite(composed(*assets["wizard"], .78), wizard_bar)
    scene.alpha_composite(composed(*assets["shield"], .62), shield_bar)
    scene.alpha_composite(composed(*assets["monster"], .38, .62), monster_bar)

    out = Image.new("RGBA", (160, 104), "#212535")
    out.alpha_composite(scene.crop((0, 102, 160, 166)), (0, 0))
    states = ((1, 0), (.65, 0), (.4, .65), (.15, 0), (0, 0))
    for row, role in enumerate(("wizard", "shield", "monster")):
        for column, (amount, previous) in enumerate(states):
            out.alpha_composite(composed(*assets[role], amount, previous), (8 + column * 30, 70 + row * 11))
    return out.resize((out.width * 4, out.height * 4), NEAREST)


def main():
    assets = {
        role: (strip(colors, glint=role == "shield"), strip(SHIELD_CHIP if role == "shield" else CHIP))
        for role, colors in FILLS.items()
    }
    frame().save(HERE / FILES["monster"]["frame"])
    for role, (fill, _) in assets.items():
        fill.save(HERE / FILES[role]["fill"])
    assets["monster"][1].save(HERE / FILES["monster"]["chip"])
    assets["shield"][1].save(HERE / FILES["shield"]["chip"])

    detailed = V1 / "meadow-wave-mobile/detailed"
    layout = json.loads((detailed / "manifest.json").read_text(encoding="utf-8"))
    wizard = first_frame(V1 / "wizard/idle/hood_staff_idle.png")
    slime = first_frame(V1 / "meadow-slime/idle/slime32_idle.png")
    scale = layout["slime_presentation"]["scale"]
    mobile_slime = slime.resize(tuple(round(dimension * scale) for dimension in slime.size), NEAREST)
    mobile_pivot = (round(16 * scale), round(28 * scale))
    offsets = {
        "wizard": anchor(wizard),
        "slime": anchor(slime),
        "slimeMobile": anchor(mobile_slime, mobile_pivot),
    }

    manifest = {
        "pixelsPerUnit": 32,
        "filter": "Point",
        "barSizePx": [W, H],
        "files": FILES["monster"],
        "variants": FILES,
        "fillOriginPx": INNER[:2],
        "fillSizePx": INNER[2:],
        "fillRule": "채움 너비 = round(22 × 현재량/최대량). 현재량이 0보다 크면 최소 1px.",
        "headGapPx": HEAD_GAP,
        "barTopLeftFromFeetPx": {
            **offsets,
            "note": "대기 첫 프레임과 좌상단 원점 기준. slimeMobile은 75% 표시용. 머리 높이가 달라지는 동작에서는 표시 크기의 머리 꼭대기를 기준으로 바를 놓는다.",
        },
        "shieldTopLeftFromWizardBarPx": SHIELD_OFFSET,
        "timing": {
            "chipHoldMs": 350,
            "chipDrainMs": 250,
            "hideWhenFullForEnemies": True,
            "hideWhenShieldDepleted": True,
            "hideAfterDeathMs": 0,
        },
        "colors": {
            "outline": OUTLINE,
            "track": [TRACK, TRACK],
            "fill": FILLS["monster"],
            "chip": CHIP,
            "wizardFill": FILLS["wizard"],
            "shieldFill": FILLS["shield"],
            "shieldChip": SHIELD_CHIP,
        },
    }
    (HERE / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    preview(wizard, mobile_slime, mobile_pivot, offsets, assets, layout).save(HERE / "preview.png", optimize=True)


if __name__ == "__main__":
    main()

"""Build the meadow game's carved UI frames and Unity 9-slice sprites."""

import json
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5
from zipfile import ZIP_DEFLATED, ZipFile

from PIL import Image, ImageColor, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
GAME = HERE.parents[2]
PACK = HERE / "package"
SPRITES = PACK / "Assets/SpellsToGo/UI/Sprites"
TILE = 12
NEAREST = Image.Resampling.NEAREST
INK = "#222034"
NAVY = "#28283F"
WOOD = "#4F3333"
BRONZE = "#8B6755"
COPPER = "#E4AA84"
GOLD = "#EAB853"
PARCHMENT = "#F8CFAB"
SLATE = "#505276"
STONE = "#393B5B"
LICHEN = "#D3DAA5"
CREAM = "#FFDBAD"
SCROLL_EDGE = "#F1B087"
SCROLL_SHADOW = "#906047"
WHITE = "#F0FCFF"

# Top highlight, rim, inset rule and field.
FRAMES = {
    "panel": (COPPER, BRONZE, BRONZE, WOOD),
    "nameplate": (COPPER, BRONZE, STONE, NAVY),
    "button-normal": (COPPER, WOOD, WOOD, BRONZE),
    "button-highlighted": (PARCHMENT, GOLD, WOOD, BRONZE),
    "button-pressed": (BRONZE, WOOD, INK, WOOD),
    "button-disabled": (SLATE, STONE, STONE, NAVY),
}


def save_sprite(name, image, border):
    path = SPRITES / f"{name}.png"
    image.save(path, optimize=True)
    guid = uuid5(NAMESPACE_URL, f"spells-to-go/ui/{path.name}").hex
    path.with_suffix(".png.meta").write_text(f"""fileFormatVersion: 2
guid: {guid}
TextureImporter:
  serializedVersion: 13
  mipmaps:
    enableMipMap: 0
    sRGBTexture: 1
  isReadable: 0
  textureSettings:
    serializedVersion: 2
    filterMode: 0
    aniso: 1
    mipBias: 0
    wrapU: 1
    wrapV: 1
    wrapW: 1
  nPOTScale: 0
  spriteMode: 1
  spriteExtrude: 1
  spriteMeshType: 0
  spritePixelsToUnits: 32
  spritePivot: {{x: 0.5, y: 0.5}}
  spriteBorder: {{x: {border}, y: {border}, z: {border}, w: {border}}}
  alphaUsage: 1
  alphaIsTransparency: 1
  textureType: 8
  textureShape: 1
  maxTextureSize: 2048
  platformSettings:
  - serializedVersion: 3
    buildTarget: DefaultTexturePlatform
    maxTextureSize: 2048
    textureFormat: -1
    textureCompression: 0
    compressionQuality: 50
    crunchedCompression: 0
    overridden: 0
""", encoding="utf-8")


def frame(colors, *, corner_stones):
    highlight, rim, inset_rule, field = colors
    extent = TILE * 3 - 1
    image = Image.new("RGBA", (extent + 1, extent + 1))
    draw = ImageDraw.Draw(image)

    def bevel(inset, chamfer, color):
        left, right = inset, extent - inset
        draw.polygon(
            [(left + chamfer, left), (right - chamfer, left), (right, left + chamfer),
             (right, right - chamfer), (right - chamfer, right), (left + chamfer, right),
             (left, right - chamfer), (left, left + chamfer)],
            fill=color,
        )

    bevel(0, 3, INK)
    bevel(1, 3, rim)
    bevel(2, 2, inset_rule)
    bevel(3, 1, field)
    draw.line((5, 1, extent - 5, 1), fill=highlight)

    if corner_stones:
        for flip_x in (False, True):
            for flip_y in (False, True):
                x = extent - 3 if flip_x else 3
                y = extent - 3 if flip_y else 3
                draw.polygon([(x-2, y), (x, y-2), (x+2, y), (x, y+2)], fill=INK)
                draw.line((x-1, y, x+1, y), fill=SLATE)
                draw.point((x, y-1), fill=LICHEN)
    return image


def chamfer(draw, box, cut, color):
    x0, y0, x1, y1 = box
    draw.polygon([
        (x0 + cut, y0), (x1 - cut, y0), (x1, y0 + cut),
        (x1, y1 - cut), (x1 - cut, y1), (x0 + cut, y1),
        (x0, y1 - cut), (x0, y0 + cut),
    ], fill=color)


def dialogue_frame():
    image = Image.new("RGBA", (36, 36))
    draw = ImageDraw.Draw(image)
    chamfer(draw, (0, 0, 35, 35), 5, INK)
    chamfer(draw, (1, 1, 34, 33), 5, WOOD)
    draw.line((7, 1, 28, 1), fill=BRONZE)
    draw.line((9, 2, 26, 2), fill=COPPER)
    draw.line((1, 8, 1, 26), fill=BRONZE)
    draw.line((7, 32, 28, 32), fill=BRONZE)
    chamfer(draw, (3, 3, 32, 31), 4, BRONZE)
    chamfer(draw, (4, 4, 31, 30), 3, COPPER)
    chamfer(draw, (5, 5, 30, 29), 3, PARCHMENT)
    for right, bottom in ((False, False), (True, False), (False, True), (True, True)):
        x, y = (30 if right else 5), (29 if bottom else 5)
        draw.polygon([(x-2, y-3), (x+1, y-3), (x+3, y-1),
                      (x+3, y+1), (x+1, y+3), (x-1, y+3),
                      (x-3, y+1), (x-3, y-1)], fill=INK)
        draw.polygon([(x-1, y-2), (x+1, y-2), (x+2, y-1),
                      (x+2, y+1), (x, y+2), (x-2, y)], fill=STONE)
        draw.line((x-1, y-1, x+1, y-1), fill=SLATE)
        draw.point((x-1, y-1), fill=LICHEN if not bottom else COPPER)
        draw.point((x+1, y+1), fill=BRONZE)
    return image


def dialogue_next():
    image = Image.new("RGBA", (7, 5))
    draw = ImageDraw.Draw(image)
    draw.polygon([(0, 0), (6, 0), (6, 1), (3, 4), (0, 1)], fill=WOOD)
    draw.line((2, 1, 4, 1), fill=GOLD)
    draw.point((3, 2), fill=GOLD)
    return image


def dialogue_tail():
    image = Image.new("RGBA", (24, 12))
    draw = ImageDraw.Draw(image)
    draw.polygon([(2, 0), (21, 0), (13, 10), (11, 11), (9, 10)], fill=INK)
    draw.polygon([(4, 0), (19, 0), (12, 9), (10, 9)], fill=BRONZE)
    draw.polygon([(5, 0), (18, 0), (11, 8)], fill=PARCHMENT)
    return image


def speaker_scroll():
    image = Image.new("RGBA", (36, 36))
    draw = ImageDraw.Draw(image)
    draw.polygon([(2, 7), (5, 3), (11, 3), (14, 7), (28, 7), (33, 10),
               (34, 26), (34, 30), (32, 33), (27, 33), (24, 30), (7, 30),
               (4, 28), (4, 15), (2, 12)], fill=WOOD)
    draw.polygon([(3, 8), (6, 4), (10, 4), (12, 6), (10, 10), (5, 12), (3, 11)],
              fill=SCROLL_SHADOW)
    draw.line([(4, 8), (7, 5), (10, 5)], fill=COPPER)
    draw.polygon([(5, 10), (9, 7), (28, 7), (32, 10), (33, 28), (29, 31),
               (25, 30), (8, 30), (5, 27)], fill=SCROLL_EDGE)
    draw.polygon([(7, 11), (10, 8), (27, 8), (30, 11), (31, 26), (27, 28),
               (9, 28), (7, 26)], fill=CREAM)
    draw.line([(8, 11), (10, 9), (27, 9), (29, 11)], fill=WHITE)
    draw.line([(7, 26), (9, 28), (25, 28)], fill=SCROLL_SHADOW)
    draw.polygon([(27, 28), (30, 26), (33, 26), (33, 30), (31, 32), (28, 32)],
              fill=SCROLL_SHADOW)
    draw.line([(28, 30), (30, 28), (32, 28)], fill=PARCHMENT)
    draw.point((31, 30), fill=WOOD)
    return image


def spell_clasp():
    image = Image.new("RGBA", (12, 12))
    draw = ImageDraw.Draw(image)
    draw.polygon([(5, 0), (7, 0), (8, 4), (11, 5), (11, 7), (8, 8),
                  (7, 11), (5, 11), (4, 8), (0, 7), (0, 5), (4, 4)], fill=INK)
    draw.polygon([(6, 1), (7, 5), (10, 6), (7, 7), (6, 10), (5, 7), (1, 6), (5, 5)], fill=GOLD)
    draw.point((6, 6), fill=PARCHMENT)
    return image


def panel_crest():
    image = Image.new("RGBA", (36, 12))
    draw = ImageDraw.Draw(image)
    for offset in (0, 1):
        def wing(points):
            return [(35 - x if offset else x, y) for x, y in points]

        draw.polygon(wing([(0, 6), (4, 6), (8, 2), (14, 1), (18, 5),
                           (18, 10), (9, 10), (5, 9), (1, 9)]), fill=INK)
        draw.polygon(wing([(2, 7), (5, 7), (9, 3), (13, 2), (16, 5),
                           (16, 8), (9, 9), (6, 8)]), fill=WOOD)
        draw.line(wing([(4, 7), (7, 7), (10, 4), (13, 3), (15, 4)]), fill=BRONZE)
        draw.line(wing([(8, 7), (11, 5), (14, 5)]), fill=COPPER)
    image.alpha_composite(spell_clasp(), (12, 0))
    return image


def sliced(image, width, height):
    result = Image.new("RGBA", (width, height))
    x_edges = (0, TILE, width - TILE, width)
    y_edges = (0, TILE, height - TILE, height)
    for row in range(3):
        for col in range(3):
            patch = image.crop((col * TILE, row * TILE, (col + 1) * TILE, (row + 1) * TILE))
            size = (x_edges[col + 1] - x_edges[col], y_edges[row + 1] - y_edges[row])
            result.paste(patch.resize(size, NEAREST), (x_edges[col], y_edges[row]))
    for left, top in ((0, 0), (width - TILE, 0), (0, height - TILE), (width - TILE, height - TILE)):
        x = 0 if left == 0 else 2 * TILE
        y = 0 if top == 0 else 2 * TILE
        assert result.crop((left, top, left + TILE, top + TILE)).tobytes() == image.crop(
            (x, y, x + TILE, y + TILE)
        ).tobytes()
    return result


def preview(sprites, ornaments):
    image = Image.new("RGB", (984, 618), INK)
    draw = ImageDraw.Draw(image)
    heading = ImageFont.truetype("C:/Windows/Fonts/malgunbd.ttf", 32)
    body = ImageFont.truetype("C:/Windows/Fonts/malgun.ttf", 20)
    small = ImageFont.truetype("C:/Windows/Fonts/malgun.ttf", 17)
    cream = PARCHMENT

    def place(sprite, x, y):
        enlarged = sprite.resize((sprite.width * 3, sprite.height * 3), NEAREST)
        image.paste(enlarged, (x, y), enlarged)

    def label(x, y, value, font=body, fill=cream):
        draw.text((x, y), value, font=font, fill=fill)

    meadow = GAME / "exports/v1/meadow-wave-mobile/detailed/stage-01/mountains.png"
    with Image.open(meadow) as background:
        backdrop = background.convert("RGB").crop((0, 10, 160, 71)).resize((960, 366), NEAREST)
    image.paste(Image.blend(backdrop, Image.new("RGB", backdrop.size, INK), 0.56), (12, 101))
    label(38, 26, "주문 넣고 갑니다", heading)
    label(39, 71, "Unity UI · 12×12px 타일 · 9슬라이스", small, LICHEN)

    place(ornaments["dialogue-tail"], 550, 371)
    place(sliced(sprites["panel"], 144, 76), 38, 158)
    place(ornaments["panel-crest"], 200, 143)
    place(sliced(sprites["dialogue"], 144, 76), 514, 158)
    place(sliced(sprites["speaker-scroll"], 76, 34), 536, 112)
    draw.text((650, 160), "초원 마법 상인", font=body, fill=WOOD, anchor="mm")
    label(71, 196, "보유 주문", body)
    draw.line((72, 232, 433, 232), fill=BRONZE, width=2)
    for index, (spell, name) in enumerate((("fire-bolt", "파이어 볼트"), ("charged-bolt", "차지드 볼트"), ("magic-bolt", "매직 볼트"))):
        x = 75 + 125 * index
        place(sliced(sprites["nameplate"], 34, 28), x, 247)
        with Image.open(GAME / f"exports/v1/wood-spell-cards/skill-art/basic/{spell}.png") as art:
            place(art.convert("RGBA"), x + 15, 253)
        draw.text((x + 51, 344), name, font=small, fill=PARCHMENT, anchor="mm")

    label(553, 214, "다음 길에 쓸 주문을 골라 봐.", body, WOOD)
    label(553, 250, "오늘은 파이어 볼트가 잘 나가.", body, WOOD)
    draw.line((552, 295, 899, 295), fill=COPPER, width=2)
    label(553, 317, "주문을 챙기고 초원으로", small, WOOD)
    label(39, 426, "버튼 상태", body, "#F0FCFF")
    states = (
        ("normal", "기본"), ("highlighted", "강조"),
        ("pressed", "눌림"), ("disabled", "비활성"),
    )
    for index, (state, title) in enumerate(states):
        x = 38 + index * 234
        place(sliced(sprites[f"button-{state}"], 68, 29), x, 460)
        color = "#E4AA84" if state == "disabled" else cream
        draw.text((x + 102, 502 + (2 if state == "pressed" else 0)), "전투 시작",
                  font=body, fill=color, anchor="mm")
        draw.text((x + 102, 572), title, font=small, fill=cream, anchor="mm")
    return image


def build():
    SPRITES.mkdir(parents=True, exist_ok=True)
    reference = PACK / "Reference"
    reference.mkdir(exist_ok=True)
    palette = set(json.loads((GAME / "palettes/project.json").read_text(encoding="utf-8")))
    allowed = {ImageColor.getrgb(color) for color in palette}
    allowed.update(ImageColor.getrgb(color) for color in (CREAM, SCROLL_EDGE, SCROLL_SHADOW))
    sprites = {
        "panel": frame(FRAMES["panel"], corner_stones=True),
        "dialogue": dialogue_frame(),
        **{name: frame(colors, corner_stones=False) for name, colors in FRAMES.items() if name != "panel"},
        "speaker-scroll": speaker_scroll(),
    }
    for width in (48, 76, 112):
        sliced(sprites["speaker-scroll"], width, 34)
    ornaments = {"dialogue-tail": dialogue_tail(), "spell-clasp": spell_clasp(),
                 "panel-crest": panel_crest()}
    atlas = Image.new("RGBA", (TILE * 12, TILE * 9))
    mapping = {}
    for index, (name, sprite) in enumerate(sprites.items()):
        assert sprite.size == (TILE * 3, TILE * 3)
        col, row = (0, 6) if name == "speaker-scroll" else (index % 4 * 3, index // 4 * 3)
        atlas.paste(sprite, (col * TILE, row * TILE))
        mapping[name] = {"col": col, "row": row, "columns": 3, "rows": 3}
        save_sprite(name, sprite, TILE)
    for name, col, row in (("dialogue-tail", 9, 3), ("spell-clasp", 11, 3), ("panel-crest", 9, 4)):
        sprite = ornaments[name]
        atlas.paste(sprite, (col * TILE, row * TILE))
        save_sprite(name, sprite, 0)
        mapping[name] = {"col": col, "row": row, "columns": sprite.width // TILE, "rows": 1}
    for name, sprite in {**sprites, **ornaments}.items():
        pixels = sprite.get_flattened_data()
        assert {pixel[3] for pixel in pixels} == {0, 255}, name
        assert {pixel[:3] for pixel in pixels if pixel[3]} <= allowed, name
        cell = mapping[name]
        x, y = cell["col"] * TILE, cell["row"] * TILE
        assert atlas.crop((x, y, x + sprite.width, y + sprite.height)).tobytes() == sprite.tobytes()
    next_marker = dialogue_next()
    assert next_marker.size == (7, 5)
    assert {pixel[3] for pixel in next_marker.get_flattened_data()} == {0, 255}
    assert {pixel[:3] for pixel in next_marker.get_flattened_data() if pixel[3]} <= allowed
    save_sprite("dialogue-next", next_marker, 0)
    atlas.save(reference / "ui-tiles-12px.png", optimize=True)
    (reference / "ui-tiles-12px.json").write_text(
        json.dumps({"tileSize": TILE, "origin": "top-left", "sprites": mapping}, indent=2) + "\n",
        encoding="utf-8",
    )
    preview(sprites, ornaments).save(HERE / "spells-to-go-ui-preview.png", optimize=True)
    archive = HERE / "spells-to-go-unity-ui.zip"
    with ZipFile(archive, "w", ZIP_DEFLATED) as output:
        paths = [SPRITES / f"{name}.png" for name in (*mapping, "dialogue-next", "player-power-icon", "wave-power-icon")]
        paths += [path.with_suffix(".png.meta") for path in paths]
        paths += [reference / f"ui-tiles-12px.{ext}" for ext in ("png", "json")]
        for path in sorted(paths):
            output.write(path, path.relative_to(PACK).as_posix())
        readme = (HERE / "README.md").read_text(encoding="utf-8")
        output.writestr("README.md", readme.replace("(package/", "("))
        output.write(PACK / "dialogue.json", "dialogue.json")
        for name in ("dialogue-preview.png", "spells-to-go-ui-preview.png"):
            output.write(HERE / name, name)
    with ZipFile(archive) as output:
        assert output.testzip() is None


if __name__ == "__main__":
    build()

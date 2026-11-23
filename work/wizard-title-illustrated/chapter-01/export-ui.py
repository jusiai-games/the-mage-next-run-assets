from pathlib import Path
import json
import math

from PIL import Image, ImageDraw


def restore_button_face(button):
    # Continue the slate texture from the intact areas on both sides of the label.
    original = button.copy()
    left, right, top, bottom = 116, 397, 13, 91
    for y in range(top, bottom):
        for x in range(left, right):
            distance = x - left
            first = original.getpixel((left - 1 - distance % 95, y))
            second = original.getpixel((right + (right - 1 - x) % 95, y))
            mix = (1 - math.cos(math.pi * distance / (right - left - 1))) / 2
            opacity = min(1, (distance + 1) / 12, (right - x) / 9,
                          (y - top + 1) / 7, (bottom - y) / 6)
            underneath = original.getpixel((x, y))
            button.putpixel((x, y), tuple(round(old * (1 - opacity) +
                                                (a * (1 - mix) + b * mix) * opacity)
                                          for old, a, b in zip(underneath, first, second)))


package = Path(__file__).resolve().parents[3] / "exports/v1/meadow-tilemap"
home = package / "chapter-01-home"
preview = Image.open(home / "preview.png").convert("RGBA")
assert Image.open(home / "background.png").size == preview.size

# Crop the original button along its beveled frame.
left, top, right, bottom = 227, 1426, 743, 1529
button = preview.crop((left, top, right, bottom))
mask = Image.new("L", button.size)
ImageDraw.Draw(mask).polygon(
    [(13,0),(502,0),(515,12),(515,90),(502,102),(13,102),(0,90),(0,12)],
    fill=255,
)
button.putalpha(mask)
restore_button_face(button)
button.save(home / "button-game-start.png")

home_manifest = dict(
    canvas_px=list(preview.size),
    background="background.png",
    button=dict(file="button-game-start.png", top_left_px=[left, top],
                size_px=list(button.size), label="게임 시작"),
    title="주문 넣고 갑니다",
    subtitle="Spells to Go",
    chapter="CHAPTER 1",
)
(home / "manifest.json").write_text(
    json.dumps(home_manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)

stages = package / "stages"
manifest_path = stages / "manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
button_rect = (34,289,126,317)
manifest["split_ui"] = dict(
    foreground_without_button="stage-start-title.png",
    shared_button="button-battle-start.png",
    button_top_left_px=list(button_rect[:2]), button_size_px=[92,28],
)
manifest["runtime_text_anchors_px"] = dict(
    stage_number=[80, 45], stage_name=[80, 65], enemy_name=[80, 248], start_button=[80, 297],
)
for stage in manifest["stages"]:
    directory = stages / stage["directory"]
    foreground = Image.open(directory / "stage-start-foreground.png").convert("RGBA")
    button = foreground.crop(button_rect)
    title = foreground.copy()
    for y in range(button.height):
        shade = foreground.getpixel((0,button_rect[1]+y))
        for x in range(button.width):
            if button.getpixel((x,y)) == shade:
                button.putpixel((x,y),(0,0,0,0))
        title.paste(shade,(button_rect[0],button_rect[1]+y,button_rect[2],button_rect[1]+y+1))
    shared = stages / "button-battle-start.png"
    if stage["number"] == 1:
        button.save(shared)
    else:
        assert button.tobytes() == Image.open(shared).tobytes()
    title.save(directory / "stage-start-title.png")
    restored = title.copy()
    restored.paste(button,button_rect[:2],button.getchannel("A").point(lambda a: 255 if a else 0))
    assert restored.tobytes() == foreground.tobytes()

manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

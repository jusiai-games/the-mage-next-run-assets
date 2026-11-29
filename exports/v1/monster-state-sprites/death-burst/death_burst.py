import argparse
from collections import defaultdict
from dataclasses import dataclass
import json
from math import ceil, cos, hypot, sin
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw


FRAME_MS = 30
COLORS = ('#FFFFFF', '#FFF4D4', '#D1EDF0', '#A0C1BC', '#718783')


@dataclass(frozen=True)
class Fragment:
    x: int
    y: int
    dx: float
    dy: float
    size: int
    life: float
    warm: bool


def fragments(alpha, bounds, boss, seed):
    left, top, right, bottom = bounds
    span = max(right-left, bottom-top)
    grid = max(2, ceil(span / (10 if boss else 8)))
    groups = defaultdict(list)
    for y in range(top, bottom):
        for x in range(left, right):
            if alpha.getpixel((x, y)):
                groups[((x-left)//grid, (y-top)//grid)].append((x, y))
    rng = Random(seed)
    cells = list(groups.values())
    center_x, center_y = (left+right-1)/2, (top+bottom-1)/2
    for group in rng.sample(cells, min(len(cells), 50 if boss else 30)):
        x, y = rng.choice(group)
        rx, ry = x-center_x, y-center_y
        angle = rng.uniform(-3.14, 3.14)
        length = max(hypot(rx, ry), 4)
        speed = rng.uniform(.24, .52) * max(span, 12)
        dx = (rx/length + .37*cos(angle)) * speed
        dy = (ry/length + .28*sin(angle)) * speed * .66 - span*.10
        size = rng.choices((1, 2, 3), (3, 5, 2) if boss else (5, 4, 1))[0]
        yield Fragment(x, y, dx, dy, size, rng.uniform(.52, .99), rng.random()<.28)


def render(pose, pivot, boss=False, seed=17):
    pose = pose.convert('RGBA')
    alpha = pose.getchannel('A')
    bounds = alpha.getbbox()
    if not bounds:
        raise ValueError('The pose has no visible pixels.')
    width, height = pose.size
    if not (0 <= pivot[0] <= width and 0 <= pivot[1] <= height):
        raise ValueError('The pivot must be inside the pose or on its edge.')
    left, top, right, bottom = bounds
    span = max(right-left, bottom-top)
    margin = max(14, ceil(span*.62) + 6)
    cell = width+2*margin, height+2*margin
    effect_pivot = pivot[0]+margin, pivot[1]+margin
    floor = max(effect_pivot[1], bottom+margin)

    white = Image.new('RGBA', pose.size, 'white')
    white.putalpha(alpha)
    flash = Image.new('RGBA', cell)
    flash.paste(white, (margin, margin))
    flash_count, burst_count = (4, 12) if boss else (3, 9)
    frames = [flash] * flash_count
    pieces = list(fragments(alpha, bounds, boss, seed))
    for i in range(burst_count):
        progress = (i+1)/burst_count
        travel = 1-(1-progress)**2
        frame = Image.new('RGBA', cell)
        draw = ImageDraw.Draw(frame)
        for piece in pieces:
            local_age = progress/piece.life
            if local_age >= 1:
                continue
            x = round(margin+piece.x + piece.dx*travel)
            y = min(floor-1, round(margin+piece.y + piece.dy*travel + span*.32*progress**2))
            size = max(1, piece.size-int(local_age*2))
            if i < 2:
                color = COLORS[0]
            elif local_age < .58:
                color = COLORS[1] if piece.warm else COLORS[2]
            else:
                color = COLORS[3] if local_age < .8 else COLORS[4]
            if i < 2 and piece.size >= 2:
                tail = (x-round(piece.dx*.16), y-round(piece.dy*.16))
                draw.line((*tail, x, y), fill=COLORS[2])
            if size == 3:
                draw.polygon([(x,y-2), (x+1,y), (x,y+1), (x-1,y)], fill=color)
            elif size == 2:
                draw.line((x-1, y, x+1, y), fill=color)
                draw.point((x,y-1), fill=color)
            else:
                draw.point((x,y), fill=color)
        frames.append(frame)
    return frames, effect_pivot, flash_count*FRAME_MS


def write_sheet(destination, frames, pivot, flash_ms):
    width, height = frames[0].size
    columns = min(8, len(frames))
    rows = ceil(len(frames)/columns)
    sheet = Image.new('RGBA', (width*columns, height*rows))
    for i, frame in enumerate(frames):
        sheet.paste(frame, (i%columns*width, i//columns*height))
    sheet.save(destination)
    data = {
        'sheet': destination.name, 'cell': [width, height], 'columns': columns, 'rows': rows,
        'pivotTopLeftPx': pivot, 'pivotUnity': [pivot[0]/width, 1-pivot[1]/height],
        'pixelsPerUnit': 32, 'filter': 'Point', 'frameMs': FRAME_MS, 'frameCount': len(frames),
        'frameOrder': 'row-major', 'loop': False, 'flashMs': flash_ms, 'durationMs': len(frames)*FRAME_MS,
    }
    destination.with_suffix('.json').write_text(json.dumps(data, indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Turn a single transparent character pose into a white flash and pixel burst.')
    parser.add_argument('pose', type=Path)
    parser.add_argument('sheet', type=Path)
    parser.add_argument('--pivot', nargs=2, type=int, required=True, metavar=('X', 'Y'))
    parser.add_argument('--boss', action='store_true')
    parser.add_argument('--seed', type=int, default=17)
    args = parser.parse_args()
    with Image.open(args.pose) as image:
        write_sheet(args.sheet, *render(image, args.pivot, args.boss, args.seed))

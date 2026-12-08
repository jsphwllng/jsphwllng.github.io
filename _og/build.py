import re
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "_og/fonts"
W, H, PAD = 1200, 630, 88
GREY = (128, 128, 128)


def font(name, size):
    return ImageFont.truetype(str(FONTS / f"Inter-{name}.ttf"), size)


def wrap(d, text, f, width):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if d.textlength(trial, font=f) <= width or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    return lines + [line] if line else lines


def tracked(d, xy, text, f, fill, track):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + track


def card(title, description, out):
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    tracked(d, (PAD, PAD), "JOSEPH WELLING", font("Medium", 28), (0, 0, 0), 28 * 0.08)
    y = PAD + 80
    big = font("Medium", 60)
    title = re.sub(r"(^|\s)(\W*)(\w)", lambda m: m[1] + m[2] + m[3].upper(), title)
    title_lines = wrap(d, title, big, W - 2 * PAD)[:3]
    for line in title_lines:
        d.text((PAD, y), line, font=big, fill=(0, 0, 0))
        y += 76
    if description and len(title_lines) < 3:
        reg = font("Regular", 32)
        for line in wrap(d, description, reg, W - 2 * PAD)[:2]:
            d.text((PAD, y + 16), line, font=reg, fill=GREY)
            y += 44
    d.text((PAD, H - PAD - 30), "josephwelling.com", font=font("Regular", 30), fill=GREY)
    img.save(out, optimize=True)


def favicons():
    for size, name in [(64, "favicon.png"), (180, "apple-touch-icon.png")]:
        img = Image.new("RGB", (size, size), "white")
        d = ImageDraw.Draw(img)
        f = font("Regular", size)
        box = d.textbbox((0, 0), "J", font=f)
        f = font("Regular", int(size * size * 0.9 / (box[3] - box[1])))
        box = d.textbbox((0, 0), "J", font=f)
        x = (size - (box[2] - box[0])) / 2 - box[0]
        y = (size - (box[3] - box[1])) / 2 - box[1]
        d.text((x, y), "J", font=f, fill="black")
        img.save(ROOT / name, optimize=True)


def main():
    out_dir = ROOT / "og"
    out_dir.mkdir(exist_ok=True)
    for post in sorted((ROOT / "_blog").glob("*.md")):
        fm = yaml.safe_load(re.match(r"---\n(.*?)\n---", post.read_text(), re.S).group(1))
        card(fm["title"], fm.get("description"), out_dir / f"{post.stem}.png")
    favicons()


if __name__ == "__main__":
    main()

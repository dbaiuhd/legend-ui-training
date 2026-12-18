"""Compare one to four local UI images at a common viewing scale (Pillow)."""

import argparse
from pathlib import Path

from PIL import Image, ImageColor, ImageFilter, ImageOps


def preview(path, background):
    with Image.open(path) as source:
        image = ImageOps.exif_transpose(source).convert("RGBA")
    image.thumbnail((448, 448), Image.Resampling.LANCZOS)
    base = Image.new("RGB", image.size, background)
    base.paste(image, mask=image.getchannel("A"))
    return base


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", type=Path, nargs="+")
    parser.add_argument("-o", "--output", type=Path, required=True)
    parser.add_argument("--background", default="#202020")
    args = parser.parse_args()
    if len(args.images) > 4 or args.output.suffix.lower() != ".png":
        parser.error("Provide 1-4 images and a new PNG output path.")

    background = ImageColor.getcolor(args.background, "RGB")
    images = [preview(path, background) for path in args.images]
    gap = 12
    height = max(image.height for image in images)
    width = sum(image.width for image in images) + gap * (len(images) - 1)
    sheet = Image.new("RGB", (width, 2 * height + gap), background)
    x = 0
    for image in images:
        y = (height - image.height) // 2
        sheet.paste(image, (x, y))
        values = ImageOps.grayscale(image).filter(ImageFilter.GaussianBlur(2.5))
        sheet.paste(values, (x, y + height + gap))
        x += image.width + gap
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("xb") as stream:
        sheet.save(stream, format="PNG")


if __name__ == "__main__":
    main()

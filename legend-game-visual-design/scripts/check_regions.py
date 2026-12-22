"""Compare protected rectangles and their outside margins on aligned UI stills."""

import argparse
import json

from PIL import Image, ImageChops, ImageOps


def load_still(path):
    with Image.open(path) as image:
        if getattr(image, "n_frames", 1) != 1:
            raise ValueError("Select the same frame from each source first.")
        return ImageOps.exif_transpose(image).convert("RGBA")


def counts(delta, box, threshold):
    hist = delta.crop(box).histogram()
    return {"pixels": sum(hist), "changed": sum(hist[1:]), "over": sum(hist[threshold + 1:])}


def compare(before, after, rects, pad=8, threshold=10):
    if before.size != after.size:
        raise ValueError("Canvas sizes differ. Align explicitly; no automatic rescaling.")
    if pad < 0 or not 0 <= threshold <= 255:
        raise ValueError("Expected nonnegative padding and a threshold from 0 to 255.")
    w, h = before.size
    r, g, b, a = ImageChops.difference(before, after).split()
    # Count a changed pixel only once, even when several channels differ.
    peak = ImageChops.lighter(ImageChops.lighter(r, g), ImageChops.lighter(b, a))
    rows = []
    for x, y, width, height in rects:
        right, bottom = x + width, y + height
        if not (0 <= x < right <= w and 0 <= y < bottom <= h):
            raise ValueError(f"Rectangle outside canvas or empty: {(x, y, width, height)}")
        core = counts(peak, (x, y, right, bottom), threshold)
        outer = counts(peak, (max(0, x-pad), max(0, y-pad), min(w, right+pad), min(h, bottom+pad)), threshold)
        ring = {k: outer[k] - core[k] for k in core}
        rows.append({"xywh": [x, y, width, height], "inside": core, "outside_band": ring})
    return {"size": [w, h], "pad": pad, "threshold": threshold, "regions": rows}


def composite(image, rgb):
    return Image.alpha_composite(Image.new("RGBA", image.size, (*rgb, 255)), image)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before")
    parser.add_argument("after")
    parser.add_argument("--rect", nargs=4, type=int, action="append", required=True,
                        metavar=("X", "Y", "WIDTH", "HEIGHT"))
    parser.add_argument("--pad", type=int, default=8)
    parser.add_argument("--threshold", type=int, default=10)
    parser.add_argument("--matte", nargs=3, type=int, action="append", default=[],
                        metavar=("R", "G", "B"),
                        help="Also compare both stills on this opaque RGB background; repeatable.")
    args = parser.parse_args()
    try:
        if any(not 0 <= channel <= 255 for rgb in args.matte for channel in rgb):
            raise ValueError("Matte channels must be from 0 to 255.")
        before, after = load_still(args.before), load_still(args.after)
        result = compare(before, after, args.rect, args.pad, args.threshold)
        if args.matte:
            result["on_matte"] = []
            for rgb in args.matte:
                view = compare(composite(before, rgb), composite(after, rgb),
                               args.rect, args.pad, args.threshold)
                result["on_matte"].append({"rgb": rgb, "regions": view["regions"]})
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result))


if __name__ == "__main__":
    main()

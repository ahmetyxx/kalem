import argparse
from pathlib import Path

from PIL import Image, ImageFilter, ImageOps


def enhance(photo, grayscale):
    luminance, cb, cr = photo.convert("YCbCr").split()
    smoothed = luminance.filter(ImageFilter.MedianFilter(size=3))
    luminance = Image.blend(luminance, smoothed, 0.25)
    contrast = ImageOps.autocontrast(luminance, cutoff=0.5)
    luminance = Image.blend(luminance, contrast, 0.35)
    luminance = luminance.filter(ImageFilter.UnsharpMask(radius=1.5, percent=90, threshold=4))
    if grayscale:
        return luminance
    return Image.merge("YCbCr", (luminance, cb, cr)).convert("RGB")


def main():
    parser = argparse.ArgumentParser(description="Kalem kamera fotografini iyilestirir.")
    parser.add_argument("source", type=Path, help="Kameradan indirilen fotograf")
    parser.add_argument("output", type=Path, help="Iyilestirilmis fotograf icin yeni PNG yolu")
    parser.add_argument("--grayscale", action="store_true", help="Gri tonlamali cikti olustur")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".png":
        parser.error("Cikti dosyasi .png uzantili olmali.")

    with Image.open(args.source) as source:
        photo = ImageOps.exif_transpose(source)
        improved = enhance(photo, args.grayscale)
    with args.output.open("xb") as output:
        improved.save(output, format="PNG")
    print(f"{improved.width} x {improved.height} -> {args.output}")


if __name__ == "__main__":
    main()

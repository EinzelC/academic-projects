from pathlib import Path

from PIL import Image


def main():
    folder = Path(__file__).parent
    tiff_files = sorted(folder.glob("watertower*.tif"))

    if not tiff_files:
        raise FileNotFoundError(f"No water tower TIFF images found in {folder}")

    for tiff_path in tiff_files:
        png_path = tiff_path.with_suffix(".png")
        with Image.open(tiff_path) as image:
            image.save(png_path, format="PNG")
        print(f"Converted {tiff_path.name} to {png_path.name}")


if __name__ == "__main__":
    main()
from pathlib import Path
from PIL import Image

SHEET_PATH = "txtrpack.jpg"          # Input image
OUTPUT_DIR = Path("tiles")    # Output folder
TILE_SIZE = 18                # Each tile is 18x18 pixels

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    sheet = Image.open(SHEET_PATH).convert("RGBA")
    w, h = sheet.size

    cols = w // TILE_SIZE
    rows = h // TILE_SIZE

    idx = 1
    saved = 0

    for gy in range(rows):
        for gx in range(cols):
            left   = gx * TILE_SIZE
            upper  = gy * TILE_SIZE
            right  = left + TILE_SIZE
            lower  = upper + TILE_SIZE

            tile = sheet.crop((left, upper, right, lower))

            # Skip fully transparent tiles, doesnt really work tho
            if not tile.getbbox():
                continue

            out_path = OUTPUT_DIR / f"{idx}.png"
            tile.save(out_path, format="PNG")
            saved += 1
            idx += 1

    print(f"Saved {saved} non-transparent tiles in '{OUTPUT_DIR}'")

if __name__ == "__main__":
    main()

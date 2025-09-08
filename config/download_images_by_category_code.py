# download_category_images_simple.py
import hashlib
import io
import time
from pathlib import Path

import requests
from PIL import Image

# Output folder
OUT_DIR = Path("media/products")

# Image size
WIDTH, HEIGHT = 1024, 768

# How many per category
COUNT_PER_CATEGORY = 12

# Tags per category (free, no API): uses LoremFlickr
CATEGORY_TAGS = {
    "office": "office,stationery,desk",
    "files":  "files,folders,document,stationery",
    "paper":  "paper,notebook,journal,stationery",
    "pens":   "pens,markers,writing,stationery",
    "school": "school,supplies,education,classroom",
}

# Filenames use these prefixes
PREFIX = {
    "office": "o",
    "files":  "f",
    "paper":  "pa",
    "pens":   "pe",
    "school": "s",
}

def ensure_dir(p: Path):
    p.parent.mkdir(parents=True, exist_ok=True)

def to_valid_jpeg(raw: bytes) -> bytes | None:
    """Decode with Pillow and re-encode as JPEG so files are always valid .jpg"""
    try:
        im = Image.open(io.BytesIO(raw))
        if im.mode not in ("RGB", "L"):
            im = im.convert("RGB")
        elif im.mode == "L":
            im = im.convert("RGB")
        out = io.BytesIO()
        im.save(out, format="JPEG", quality=88, optimize=True)
        return out.getvalue()
    except Exception:
        return None

def fetch_image_bytes(tags: str, seed: int) -> bytes | None:
    """
    Fetch from LoremFlickr. We use ?random=<seed> to vary results.
    Always returns bytes (may be non-JPEG), caller validates.
    """
    url = f"https://loremflickr.com/{WIDTH}/{HEIGHT}/{tags}?random={seed}"
    try:
        r = requests.get(
            url,
            timeout=30,
            headers={
                "User-Agent": "Mozilla/5.0 (CategoryFetcher/1.0)",
                "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
            },
            allow_redirects=True,
        )
        if r.status_code == 200 and r.content:
            return r.content
        return None
    except Exception:
        return None

def main():
    ensure_dir(OUT_DIR)

    # To minimize accidental duplicates, track hashes of the final JPEG bytes
    seen_hashes = set()

    for category, tags in CATEGORY_TAGS.items():
        prefix = PREFIX[category]
        print(f"\n=== {category.upper()} ===")
        saved = 0
        seed_base = int(time.time())  # seed changes per run to add variety
        attempt = 0

        while saved < COUNT_PER_CATEGORY:
            attempt += 1
            seed = seed_base + attempt  # vary result
            raw = fetch_image_bytes(tags, seed)
            if not raw:
                print(f"  [{saved+1:02d}] fetch failed (seed={seed}) — retrying...")
                time.sleep(0.2)
                continue

            jpeg = to_valid_jpeg(raw)
            if not jpeg:
                print(f"  [{saved+1:02d}] invalid image bytes — retrying...")
                time.sleep(0.2)
                continue

            # Deduplicate within this run
            h = hashlib.sha1(jpeg).hexdigest()
            if h in seen_hashes:
                print(f"  [{saved+1:02d}] duplicate image — retrying...")
                time.sleep(0.2)
                continue
            seen_hashes.add(h)

            # Save with proper name (o1..o12, f1..f12, etc.)
            idx = saved + 1
            filename = OUT_DIR / f"{prefix}{idx}.jpg"
            with open(filename, "wb") as f:
                f.write(jpeg)

            print(f"  [{idx:02d}] saved -> {filename}")
            saved += 1
            time.sleep(0.25)  # be polite

    print("\nDone! Images saved under:", OUT_DIR.resolve())

if __name__ == "__main__":
    main()

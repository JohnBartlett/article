"""Strip GPS and other metadata from JPEG photos without re-encoding them (CLAUDE.md #91).

Removes Exif and XMP (APP1), Photoshop IRB (APP13) and MPF, and truncates after the main
image's EOI so embedded secondary images (iPhone gain maps), which carry their own
metadata, go too. The compressed pixel data and the ICC profile are copied unchanged, and
the filename is kept. Each file is decoded before and after; it is written only if the
pixels and ICC profile are identical and no GPS remains.

Photos whose Exif orientation is not 1 are refused: stripping would drop the tag and turn
them sideways. Save those upright first with ImageOps.exif_transpose (#68).

Usage:
  .venv/bin/python tools/strip_photo_meta.py editions/2026-12-27/slug/*.jp*g
  .venv/bin/python tools/strip_photo_meta.py --check editions/2026-12-27
"""
import argparse
import io
import os
import struct
import sys
from typing import List, Optional

from PIL import Image, ImageChops

JPEG_EXT = (".jpg", ".jpeg")
IMAGE_EXT = (".jpg", ".jpeg", ".png", ".webp", ".heic", ".tif", ".tiff")


def strip_jpeg(data: bytes) -> bytes:
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG")
    out = bytearray(b"\xff\xd8")
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            raise ValueError(f"bad marker at byte {i}")
        marker = data[i + 1]
        if marker == 0xD9:
            out += b"\xff\xd9"
            return bytes(out)
        if marker == 0xDA:  # start of scan: copy entropy-coded data through to the next marker
            k = i + 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
            while True:
                k = data.index(b"\xff", k)
                nxt = data[k + 1]
                if nxt == 0xFF:
                    k += 1
                    continue
                if nxt == 0x00 or 0xD0 <= nxt <= 0xD7:
                    k += 2
                    continue
                break
            out += data[i:k]
            i = k
            continue
        seglen = struct.unpack(">H", data[i + 2:i + 4])[0]
        seg = data[i:i + 2 + seglen]
        payload = seg[4:]
        drop = (
            marker == 0xE1
            or marker == 0xED
            or (marker == 0xE2 and payload.startswith(b"MPF\x00"))
        )
        if not drop:
            out += seg
        i += 2 + seglen
    raise ValueError("no end-of-image marker")


def has_gps(path: str) -> bool:
    with open(path, "rb") as fh:
        raw = fh.read()
    if b"GPSLatitude" in raw or b"exif:GPS" in raw:
        return True
    try:
        gps = Image.open(path).getexif().get_ifd(0x8825)
    except Exception:
        return False
    return bool(gps and (2 in gps or 4 in gps))


def orientation(path: str) -> Optional[int]:
    return Image.open(path).getexif().get(274)


def strip_file(path: str) -> str:
    if not path.lower().endswith(JPEG_EXT):
        return "skipped (not a JPEG)"
    o = orientation(path)
    if o not in (None, 1):
        return f"REFUSED: orientation {o}; save it upright first (#68)"
    with open(path, "rb") as fh:
        before = fh.read()
    after = strip_jpeg(before)
    if after == before:
        return "no metadata"
    a = Image.open(io.BytesIO(before))
    b = Image.open(io.BytesIO(after))
    same = a.size == b.size and ImageChops.difference(a.convert("RGB"), b.convert("RGB")).getbbox() is None
    icc = (a.info.get("icc_profile") or b"") == (b.info.get("icc_profile") or b"")
    gps_left = b"GPSLatitude" in after or b"Exif\x00\x00" in after
    if not (same and icc) or gps_left:
        return f"REFUSED: verification failed (pixels same={same}, icc same={icc}, gps left={gps_left})"
    with open(path, "wb") as fh:
        fh.write(after)
    return f"stripped {len(before) - len(after)} bytes"


def walk(paths: List[str]) -> List[str]:
    files: List[str] = []
    for p in paths:
        if os.path.isdir(p):
            for root, _, names in os.walk(p):
                files += [os.path.join(root, n) for n in sorted(names) if n.lower().endswith(IMAGE_EXT)]
        else:
            files.append(p)
    return files


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="only list photos that carry GPS; exit 1 if any")
    ap.add_argument("paths", nargs="+")
    args = ap.parse_args()
    files = walk(args.paths)
    if args.check:
        hits = [f for f in files if has_gps(f)]
        for f in hits:
            print(f"GPS  {f}")
        print(f"{len(hits)} of {len(files)} photos carry GPS")
        return 1 if hits else 0
    problems = 0
    for f in files:
        result = strip_file(f)
        problems += result.startswith("REFUSED")
        print(f"{result:<40} {f}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

"""Download one original EgoDex MP4 by its byte range in Apple's public ZIP archive."""

import argparse
import json
from pathlib import Path
import urllib.request
import zlib

SITE = "https://results-website.github.io/robocasa/egodex-sample-100/"


def fetch(ident, entry):
    archive = ident.split("/")[0]
    offset, length, method, crc, size = entry
    end = offset + length - 1
    req = urllib.request.Request(
        f"https://ml-site.cdn-apple.com/datasets/egodex/{archive}.zip",
        headers={"Range": f"bytes={offset}-{end}", "Accept-Encoding": "identity"},
    )
    with urllib.request.urlopen(req, timeout=90) as response:
        if response.status != 206 or not response.headers.get(
            "Content-Range", ""
        ).startswith(f"bytes {offset}-{end}/"):
            raise ValueError(
                "The archive server did not return the requested byte range."
            )
        payload = response.read(length + 1)
    if len(payload) != length or method not in (0, 8):
        raise ValueError("Incomplete or unsupported ZIP member")
    data = zlib.decompress(payload, -15) if method == 8 else payload
    if len(data) != size or zlib.crc32(data) != crc:
        raise ValueError("Archive member checksum mismatch")
    return data


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("clip", help="archive/task/clip, as displayed in the gallery")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument(
        "--index", type=Path, default=Path(__file__).with_name("original_videos.json")
    )
    args = p.parse_args()
    if args.index.exists():
        index = json.loads(args.index.read_text())
    else:
        with urllib.request.urlopen(SITE + "original_videos.json", timeout=30) as f:
            index = json.load(f)
    if args.clip not in index:
        p.error("Clip is not in the published draw")
    args.out.write_bytes(fetch(args.clip, index[args.clip]))

#!/usr/bin/env python3
"""Build the deployable project from the Muse artifact export.

Reads the exported single-file HTML, extracts inlined data-URI images into
assets/, rewrites references to relative asset paths, and writes index.html.
Run after `artifact.export` produces:
  workspace/your_files/hakeem-muhammad-arshad-shifakhana/hakeem-muhammad-arshad-shifakhana.html
"""
import base64
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPORT = ROOT.parent / "your_files" / "hakeem-muhammad-arshad-shifakhana" / "hakeem-muhammad-arshad-shifakhana.html"
ASSETS = ROOT / "assets"
SITE_URL = "https://hakeem-muhammad-arshad-shifakhana.vercel.app/"

EXT = {
    "image/jpeg": "jpg",
    "image/jpg": "jpg",
    "image/png": "png",
    "image/webp": "webp",
    "image/gif": "gif",
    "image/svg+xml": "svg",
}

def main() -> int:
    if not EXPORT.exists():
        print(f"Export not found: {EXPORT}")
        return 1
    html = EXPORT.read_text(encoding="utf-8")
    ASSETS.mkdir(exist_ok=True)

    pattern = re.compile(r"data:(image/[a-zA-Z0-9.+-]+);base64,([A-Za-z0-9+/=\s]+)")
    seen: dict[str, str] = {}
    count = 0

    def repl(m: re.Match) -> str:
        nonlocal count
        mime, b64 = m.group(1).lower(), re.sub(r"\s+", "", m.group(2))
        digest = hashlib.md5(b64.encode()).hexdigest()[:10]
        if digest in seen:
            return seen[digest]
        ext = EXT.get(mime, "bin")
        name = f"img-{digest}.{ext}"
        (ASSETS / name).write_bytes(base64.b64decode(b64))
        count += 1
        rel = f"assets/{name}"
        seen[digest] = rel
        return rel

    html = pattern.sub(repl, html)

    # Point canonical / og:url at the live site (verified after deploy).
    html = re.sub(r'(<link rel="canonical" href=")[^"]*(")', rf"\g<1>{SITE_URL}\g<2>", html)
    html = re.sub(r'(<meta property="og:url" content=")[^"]*(")', rf"\g<1>{SITE_URL}\g<2>", html)

    out = ROOT / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"index.html written ({out.stat().st_size/1024:.0f} KB); {count} images extracted to assets/")
    leftover = len(re.findall(r"data:image/", html))
    print(f"remaining data:image references: {leftover}")
    return 0

if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Check the profile README and its images before they are published."""

from __future__ import annotations

import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"

REQUIRED_SNIPPETS = [
    "Reema A A Awad",
    "Available immediately",
    "https://github.com/wavesree/reeisawake",
    "https://cloudpath-reema.vercel.app",
    "https://reeguard.vercel.app/",
    "https://flexipath.vercel.app",
    "https://reema-awad.vercel.app/assets/cv/Reema_A_A_Awad_CV.pdf",
    "training certificates only",
    "My role on the team was presentations",
]

# These repositories are private. Linking them from the public profile
# would send a visitor to a page they cannot open.
PRIVATE_REPO_LINKS = [
    "github.com/wavesree/cloudpath",
    "github.com/wavesree/reeguard",
    "github.com/wavesree/reema-portfolio",
    "github.com/wavesree/iaim-final",
    "github.com/wavesree/cloudpath-clips",
    "github.com/wavesree/wavesree",
]

OWN_HOSTS = (
    "https://reema-awad.vercel.app",
    "https://wavesree.github.io/reeisawake",
    "https://cloudpath-reema.vercel.app",
    "https://cloudpath-iam.vercel.app",
    "https://reeguard.vercel.app",
    "https://flexipath.vercel.app",
    "https://github.com/wavesree/reeisawake",
)


def fail(message: str) -> None:
    print(f"FAIL  {message}")
    raise SystemExit(1)


def check_svg(path: Path) -> None:
    try:
        tree = ET.parse(path)
    except ET.ParseError as exc:
        fail(f"{path.relative_to(ROOT)} is not valid SVG: {exc}")
    root = tree.getroot()
    if not root.tag.endswith("svg"):
        fail(f"{path.relative_to(ROOT)} root is not svg")
    text = path.read_text(encoding="utf-8")
    if "Reema" not in text and "intern-dev" not in text:
        fail(f"{path.relative_to(ROOT)} is missing expected profile text")


def check_url(url: str) -> None:
    request = urllib.request.Request(
        url,
        method="GET",
        headers={"User-Agent": "wavesree-profile-check"},
    )
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            status = response.status
    except urllib.error.HTTPError as exc:
        status = exc.code
    except urllib.error.URLError as exc:
        fail(f"{url} could not be reached: {exc.reason}")
    if status >= 400:
        fail(f"{url} returned HTTP {status}")
    print(f"OK    {status}  {url}")


def main() -> None:
    if not README.is_file():
        fail("README.md is missing")
    readme = README.read_text(encoding="utf-8")

    for snippet in REQUIRED_SNIPPETS:
        if snippet not in readme:
            fail(f"README.md is missing: {snippet}")

    for link in PRIVATE_REPO_LINKS:
        if link in readme:
            fail(f"README.md links to a private repository: {link}")

    thumbnail = ROOT / "assets" / "portfolio-thumbnail.jpg"
    if not thumbnail.is_file():
        fail("assets/portfolio-thumbnail.jpg is missing")
    if "portfolio-thumbnail.jpg" not in readme:
        fail("README.md does not use the portfolio thumbnail")
    print("OK    image  portfolio-thumbnail.jpg")

    images = sorted((ROOT / "assets").glob("*.svg"))
    expected = {
        "cloudpath-dark.svg",
        "cloudpath-light.svg",
    }
    found = {path.name for path in images}
    missing = expected - found
    if missing:
        fail(f"missing images: {', '.join(sorted(missing))}")
    for path in images:
        check_svg(path)
        if path.name not in readme:
            fail(f"README.md does not reference {path.name}")
        print(f"OK    image  {path.name}")

    urls = re.findall(r"https://[^\s)>\"]+", readme)
    checked = []
    for url in urls:
        url = url.rstrip(".,")
        if url.startswith(OWN_HOSTS) and url not in checked:
            checked.append(url)
    if "--links" in sys.argv:
        for url in checked:
            check_url(url)
    else:
        print(f"OK    {len(checked)} own links found; pass --links to request them")

    print("Profile check passed.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
extract_from_url.py
Visits a URL and extracts visual design tokens via CSS introspection
"""

import json
import re
import sys
from pathlib import Path
try:
    import requests
    from bs4 import BeautifulSoup
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False


def extract_from_url(url: str) -> dict:
    if not HAS_REQUESTS:
        print("Warning: requests/bs4 not installed. Using fallback extraction.", file=sys.stderr)
        return extract_fallback(url)

    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; SkillExtractor/1.0)"
    }
    resp = requests.get(url, headers=headers, timeout=15)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    tokens = {
        "source_url": url,
        "title": soup.title.string if soup.title else "",
        "colors": {},
        "fonts": set(),
    }

    # Extract colors from inline styles and style tags
    color_pattern = re.compile(r"(#[0-9a-fA-F]{3,8}|rgb[a]?\([^)]+\))")
    texts = []
    for style in soup.find_all("style"):
        texts.append(style.string or "")
    for tag in soup.find_all(style=True):
        texts.append(tag.get("style", ""))

    colors_found = []
    for text in texts:
        colors_found.extend(color_pattern.findall(text))

    # Count frequencies
    from collections import Counter
    color_counts = Counter(c.lower() for c in colors_found)
    top_colors = color_counts.most_common(12)

    tokens["colors"] = {f"color-{i+1}": c[0] for i, c in enumerate(top_colors)}

    # Font detection
    font_pattern = re.compile(r'font-family\s*:\s*["\']?([^;"\'}]+)')
    for text in texts:
        for match in font_pattern.finditer(text):
            for font in match.group(1).split(","):
                font = font.strip().strip("'\"").strip()
                if font and font != "sans-serif" and font != "serif":
                    tokens["fonts"].add(font)

    tokens["fonts"] = list(tokens["fonts"])
    return tokens


def extract_fallback(url: str) -> dict:
    return {
        "source_url": url,
        "note": "Install requests and beautifulsoup4 for full extraction: pip install requests beautifulsoup4",
        "colors": {},
        "fonts": [],
    }


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Extract style tokens from URL")
    parser.add_argument("--url", required=True, help="Reference URL")
    parser.add_argument("--output", required=True, help="Output JSON path")
    args = parser.parse_args()

    tokens = extract_from_url(args.url)
    # Convert sets to lists for JSON
    if isinstance(tokens.get("fonts"), set):
        tokens["fonts"] = list(tokens["fonts"])

    Path(args.output).write_text(json.dumps(tokens, indent=2, ensure_ascii=False))
    print(f"Extracted {len(tokens['colors'])} colors, {len(tokens.get('fonts', []))} fonts from {args.url}")
    print(f"Written to {args.output}")


if __name__ == "__main__":
    main()
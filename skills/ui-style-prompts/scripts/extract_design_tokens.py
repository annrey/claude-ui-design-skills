#!/usr/bin/env python3
"""
extract_design_tokens.py
Parses DESIGN.md YAML frontmatter and extracts structured design tokens
"""

import json
import re
import yaml
from pathlib import Path


def parse_yaml_frontmatter(text: str) -> dict:
    match = re.match(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
    if not match:
        return {}
    try:
        return yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError:
        return {}


def extract_tokens(design_md_path: str) -> dict:
    text = Path(design_md_path).read_text(encoding="utf-8")
    frontmatter = parse_yaml_frontmatter(text)

    tokens = {
        "name": frontmatter.get("name", ""),
        "description": frontmatter.get("description", ""),
        "colors": frontmatter.get("colors", {}),
        "typography": frontmatter.get("typography", {}),
        "rounded": frontmatter.get("rounded", {}),
        "spacing": frontmatter.get("spacing", {}),
        "components": frontmatter.get("components", {}),
    }

    return tokens


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Extract design tokens from DESIGN.md")
    parser.add_argument("--design", required=True, help="Path to DESIGN.md")
    parser.add_argument("--output", required=True, help="Output JSON path")
    args = parser.parse_args()

    tokens = extract_tokens(args.design)

    if not tokens["colors"] and not tokens["typography"]:
        print("Warning: No structured tokens found in YAML frontmatter. DESIGN.md may use prose-only format.")

    Path(args.output).write_text(json.dumps(tokens, indent=2, ensure_ascii=False))
    print(f"Extracted {len(tokens['colors'])} colors, {len(tokens['typography'])} type tokens")
    print(f"Written to {args.output}")


if __name__ == "__main__":
    main()
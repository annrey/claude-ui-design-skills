#!/usr/bin/env python3
"""
generate_style_prompts.py
Converts design token JSON into formatted style-prompts.md
"""

import json
from pathlib import Path


def generate_component_prompts(tokens: dict) -> list:
    prompts = []
    colors = tokens.get("colors", {})
    typography = tokens.get("typography", {})
    rounded = tokens.get("rounded", {})
    spacing = tokens.get("spacing", {})

    primary = ""
    for k, v in colors.items():
        if "primary" in k.lower() or "brand" in k.lower():
            primary = v
            break
    if not primary and colors:
        primary = list(colors.values())[0]

    # Button prompt
    btn_radius = rounded.get("md", rounded.get("sm", "8px"))
    btn_prompt = (
        f'Buttons use {{colors.primary}} ({primary}) background, '
        f'white text, {btn_radius} border-radius, '
        f'12px horizontal / 8px vertical padding. '
        f'Hover: darken by 10%. Active: darken by 15%. '
        f'Disabled: opacity 0.5.'
    )
    prompts.append(("Buttons", btn_prompt))

    # Card prompt
    card_radius = rounded.get("lg", rounded.get("md", "12px"))
    card_prompt = (
        f'Cards use white background, {card_radius} border-radius, '
        f'box-shadow for elevation, 24px padding.'
    )
    prompts.append(("Cards", card_prompt))

    # Input prompt
    input_radius = rounded.get("sm", rounded.get("md", "6px"))
    input_prompt = (
        f'Input fields use 1px solid border (#ddd), '
        f'{input_radius} border-radius, 12px padding, '
        f'focus: {primary} border, box-shadow ring. '
        f'Error: red border. Disabled: gray background.'
    )
    prompts.append(("Inputs", input_prompt))

    return prompts


def generate_page_prompt(tokens: dict) -> str:
    name = tokens.get("name", "Project")
    desc = tokens.get("description", "")
    spacing_vals = tokens.get("spacing", {})
    section_gap = spacing_vals.get("section", spacing_vals.get("2xl", "64px"))

    return (
        f'A {name} page should feel {desc[:60] if desc else "clean and modern"}. '
        f'Use {section_gap} section spacing. '
        f'Center content with max-width container. '
        f'Maintain generous whitespace between elements.'
    )


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Generate style prompts from tokens")
    parser.add_argument("--tokens", required=True, help="Path to tokens JSON")
    parser.add_argument("--output", required=True, help="Output style-prompts.md path")
    args = parser.parse_args()

    tokens = json.loads(Path(args.tokens).read_text())
    colors = tokens.get("colors", {})
    typography = tokens.get("typography", {})

    lines = []
    lines.append(f"# {tokens.get('name', 'Project')} — Style Prompts\n")
    lines.append("## Style Summary\n")
    lines.append(f"- **Source**: {tokens.get('source_url', tokens.get('name', 'Custom'))}")
    lines.append(f"- **Colors**: {len(colors)} tokens extracted")
    lines.append(f"- **Typography**: {len(typography)} type tokens\n")

    if colors:
        lines.append("## Color Palette\n")
        lines.append("| Token | Hex | Usage |")
        lines.append("|---|---|---|")
        for k, v in list(colors.items())[:12]:
            role = k.replace("-", " ").replace("_", " ").title()
            lines.append(f"| {k} | `{v}` | {role} |")
        lines.append("")

    if typography:
        lines.append("## Typography\n")
        lines.append("| Token | Font | Size | Weight |")
        lines.append("|---|---|---|---|")
        for k, v in typography.items():
            font = v.get("fontFamily", v.get("font", ""))[:30]
            size = v.get("fontSize", "")
            weight = v.get("fontWeight", "")
            lines.append(f"| {k} | {font} | {size} | {weight} |")
        lines.append("")

    lines.append("## Component Prompts\n")
    component_prompts = generate_component_prompts(tokens)
    for name, prompt in component_prompts:
        lines.append(f"### {name}\n")
        lines.append(f'"{prompt}"\n')

    lines.append("## Page Prompt\n")
    page_prompt = generate_page_prompt(tokens)
    lines.append(f'"{page_prompt}"\n')

    lines.append("## Usage\n")
    lines.append("Copy these prompts into your AI agent to generate consistent UI components.")
    lines.append("For component-specific prompts, reference the section above.")

    Path(args.output).write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {len(component_prompts)} component prompts + 1 page prompt")
    print(f"Written to {args.output}")


if __name__ == "__main__":
    main()
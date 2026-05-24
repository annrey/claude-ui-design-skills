#!/usr/bin/env python3
"""
generate_preview.py
Generates interactive HTML preview from interaction spec
"""

import json
import re
from pathlib import Path


TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — Interaction Preview</title>
<style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: system-ui, -apple-system, sans-serif; background: #f5f5f5; color: #111; padding: 2rem; }}
.preview-container {{ max-width: 1200px; margin: 0 auto; }}
.controls {{ display: flex; gap: 0.5rem; flex-wrap: wrap; margin-bottom: 2rem; padding: 1rem; background: #fff; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
.controls button {{ padding: 0.5rem 1rem; border: 1px solid #ddd; border-radius: 4px; background: #fff; cursor: pointer; font-size: 0.875rem; }}
.controls button:hover {{ background: #eee; }}
.controls button.active {{ background: #0066ff; color: #fff; border-color: #0066ff; }}
.component-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 1.5rem; }}
.component-card {{ background: #fff; border-radius: 8px; padding: 1.5rem; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
.component-card h3 {{ margin-bottom: 1rem; font-size: 0.875rem; color: #666; text-transform: uppercase; letter-spacing: 0.05em; }}
.state-badge {{ display: inline-block; padding: 0.125rem 0.5rem; font-size: 0.75rem; border-radius: 999px; background: #e0e7ff; color: #4338ca; margin-right: 0.25rem; margin-bottom: 0.5rem; }}
.component-demo {{ min-height: 60px; display: flex; align-items: center; justify-content: center; flex-direction: column; gap: 0.5rem; }}
.interactive-element {{ padding: 0.5rem 1rem; border: 1px solid #ccc; border-radius: 4px; cursor: pointer; transition: all 0.2s; }}
.interactive-element:hover {{ border-color: #0066ff; }}
.interactive-element:active {{ transform: scale(0.97); }}
.interactive-element.disabled {{ opacity: 0.5; pointer-events: none; }}
.interactive-element.loading {{ position: relative; color: transparent; }}
.interactive-element.loading::after {{ content: ''; position: absolute; width: 16px; height: 16px; border: 2px solid #ccc; border-top-color: #0066ff; border-radius: 50%; animation: spin 0.6s linear infinite; top: 50%; left: 50%; margin: -8px 0 0 -8px; }}
@keyframes spin {{ to {{ transform: rotate(360deg); }} }}
.interactive-element.error {{ border-color: #ef4444; background: #fef2f2; }}
.interactive-element.success {{ border-color: #22c55e; background: #f0fdf4; }}
.state-toggler {{ display: flex; gap: 0.25rem; flex-wrap: wrap; margin-bottom: 0.75rem; }}
.state-toggler button {{ font-size: 0.75rem; padding: 0.125rem 0.5rem; border: 1px solid #ddd; border-radius: 4px; background: #fff; cursor: pointer; }}
.state-toggler button.active {{ background: #0066ff; color: #fff; border-color: #0066ff; }}
</style>
</head>
<body>
<div class="preview-container">
<h1>{title}</h1>
<p style="color:#666;margin-bottom:2rem;">Interaction Preview — {component_count} components</p>
<div class="controls">
<button class="active" onclick="setBreakpoint('all')">All</button>
<button onclick="setBreakpoint('mobile')">Mobile 375px</button>
<button onclick="setBreakpoint('tablet')">Tablet 768px</button>
<button onclick="setBreakpoint('desktop')">Desktop 1024px</button>
<button onclick="toggleDarkMode(this)">Toggle Dark</button>
</div>
<div class="component-grid">
{components_html}
</div>
</div>
<script>
function setBreakpoint(size) {{ 
    const grid = document.querySelector('.component-grid');
    document.querySelectorAll('.controls button').forEach(b => b.classList.remove('active'));
    event.target.classList.add('active');
    const sizes = {{ mobile: '375px', tablet: '768px', desktop: '1024px', all: '100%' }};
    grid.style.maxWidth = sizes[size] || '100%';
    grid.style.gridTemplateColumns = size === 'all' ? 'repeat(auto-fill, minmax(300px, 1fr))' : '1fr';
}}
function toggleDarkMode(btn) {{
    document.body.style.background = document.body.style.background === '#111' ? '#f5f5f5' : '#111';
    document.body.style.color = document.body.style.color === '#eee' ? '#111' : '#eee';
    document.querySelectorAll('.component-card').forEach(c => {{
        c.style.background = c.style.background === '#222' ? '#fff' : '#222';
    }});
    btn.classList.toggle('active');
}}
function toggleState(btn, elementId, state) {{
    const el = document.getElementById(elementId);
    const states = ['default','hover','active','disabled','loading','error','success'];
    el.className = 'interactive-element';
    if (state !== 'default') el.classList.add(state);
    btn.parentElement.querySelectorAll('button').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
}}
</script>
</body>
</html>"""


def generate_components(spec_path: str) -> tuple:
    text = Path(spec_path).read_text() if spec_path else ""
    components = []

    component_names = re.findall(r"\|\s*(\w+)\s*\|", text)
    seen = set()
    for name in component_names:
        if name not in seen and name not in ("Element", "Default", "Hover", ""):
            seen.add(name)
            component_id = name.lower().replace(" ", "_")
            components.append({
                "name": name,
                "id": component_id,
                "states": ["default", "hover", "active", "disabled", "loading", "error", "success"],
            })

    if not components:
        components = [
            {"name": "Primary Button", "id": "btn_primary", "states": ["default","hover","active","disabled","loading"]},
            {"name": "Input Field", "id": "input_field", "states": ["default","focus","error","disabled"]},
            {"name": "Card", "id": "sample_card", "states": ["default","hover"]},
        ]

    return components


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Generate interaction preview HTML")
    parser.add_argument("--spec", default="interaction-spec.md", help="Path to spec")
    parser.add_argument("--output", default="preview.html", help="Output path")
    args = parser.parse_args()

    spec_path = Path(args.spec)
    spec_exists = spec_path.exists()

    components = generate_components(str(spec_path) if spec_exists else None)

    cards_html = []
    for comp in components:
        badges = "".join(f'<span class="state-badge">{s}</span>' for s in comp["states"])
        togglers = "".join(
            f'<button class="{"active" if s == "default" else ""}" '
            f'onclick="toggleState(this,\'{comp["id"]}\',\'{s}\')">{s}</button>'
            for s in comp["states"]
        )
        card = f'''<div class="component-card">
<h3>{comp["name"]}</h3>
<div class="state-toggler">{togglers}</div>
<div class="component-demo">
<button id="{comp["id"]}" class="interactive-element">Click me</button>
</div>
<p style="font-size:0.75rem;color:#999;margin-top:0.75rem;">States: {badges}</p>
</div>'''
        cards_html.append(card)

    html = TEMPLATE.format(
        title="UI Interaction Preview",
        component_count=len(components),
        components_html="\n".join(cards_html),
    )

    Path(args.output).write_text(html)
    print(f"Written to {args.output}")


if __name__ == "__main__":
    main()
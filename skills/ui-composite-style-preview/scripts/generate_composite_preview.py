#!/usr/bin/env python3
"""
generate_composite_preview.py
Generates full-page composite preview with all components styled consistently
"""

import json
from pathlib import Path


TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — Composite Style Preview</title>
<style>
:root {{
{root_vars}
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: var(--font-body, system-ui, -apple-system, sans-serif); background: var(--surface-default, #fff); color: var(--text-default, #111); }}
.preview-header {{ position: sticky; top: 0; z-index: 100; background: var(--surface-header, #fff); border-bottom: 1px solid var(--border-subtle, #eee); padding: 1rem 2rem; display: flex; justify-content: space-between; align-items: center; }}
.preview-header h1 {{ font-size: 1.125rem; }}
.preview-controls {{ display: flex; gap: 0.5rem; }}
.preview-controls button {{ padding: 0.375rem 0.75rem; border: 1px solid var(--border-default, #ddd); border-radius: var(--radius-sm, 4px); background: var(--surface-card, #fff); cursor: pointer; font-size: 0.8125rem; }}
.preview-controls button:hover {{ background: var(--surface-hover, #f5f5f5); }}
.preview-controls button.active {{ background: var(--primary, #0066ff); color: #fff; border-color: var(--primary, #0066ff); }}
.preview-content {{ max-width: 1200px; margin: 0 auto; padding: 2rem; }}
.section {{ margin-bottom: var(--spacing-section, 4rem); }}
.section-title {{ font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.1em; color: var(--text-muted, #999); margin-bottom: 1.5rem; }}
.component-row {{ display: flex; gap: var(--spacing-md, 1rem); flex-wrap: wrap; align-items: center; }}
.component-card {{ background: var(--surface-card, #fff); border-radius: var(--radius-lg, 12px); padding: var(--spacing-lg, 1.5rem); box-shadow: var(--shadow-card, 0 1px 3px rgba(0,0,0,0.1)); border: 1px solid var(--border-subtle, #eee); }}
.component-card.full {{ width: 100%; }}
:root.dark {{ 
--surface-default: #0a0a0a; --surface-card: #1a1a1a; --surface-header: #111;
--text-default: #eee; --text-muted: #666;
--border-subtle: #333; --border-default: #444;
}}

/* Buttons */
.btn {{ display: inline-flex; align-items: center; justify-content: center; gap: 0.5rem; font-family: var(--font-body, system-ui); font-size: var(--font-size-body, 0.875rem); font-weight: 500; padding: 0.5rem 1rem; border: 1px solid transparent; border-radius: var(--radius-md, 8px); cursor: pointer; transition: all 0.15s; text-decoration: none; line-height: 1.4; }}
.btn-primary {{ background: var(--primary, #0066ff); color: #fff; }}
.btn-primary:hover {{ filter: brightness(0.9); }}
.btn-secondary {{ background: transparent; border-color: var(--border-default, #ddd); color: var(--text-default, #111); }}
.btn-secondary:hover {{ background: var(--surface-hover, #f5f5f5); }}
.btn-ghost {{ background: transparent; color: var(--text-default, #111); }}
.btn-ghost:hover {{ background: var(--surface-hover, #f5f5f5); }}
.btn-danger {{ background: var(--danger, #ef4444); color: #fff; }}
.btn-sm {{ padding: 0.25rem 0.75rem; font-size: 0.8125rem; }}
.btn-lg {{ padding: 0.75rem 1.5rem; font-size: 1rem; }}
.btn:disabled {{ opacity: 0.5; pointer-events: none; }}

/* Cards */
.card-sample {{ background: var(--surface-card, #fff); border-radius: var(--radius-lg, 12px); padding: var(--spacing-lg, 1.5rem); box-shadow: var(--shadow-card, 0 1px 3px rgba(0,0,0,0.1)); border: 1px solid var(--border-subtle, #eee); }}

/* Inputs */
.input {{ padding: 0.5rem 0.75rem; border: 1px solid var(--border-default, #ddd); border-radius: var(--radius-sm, 6px); font-family: var(--font-body, system-ui); font-size: 0.875rem; background: var(--surface-default, #fff); color: var(--text-default, #111); }}
.input:focus {{ outline: none; border-color: var(--primary, #0066ff); box-shadow: 0 0 0 3px color-mix(in srgb, var(--primary, #0066ff) 20%, transparent); }}

/* Nav */
.nav-sample {{ display: flex; gap: var(--spacing-md, 1rem); padding: var(--spacing-md, 1rem) 0; list-style: none; }}
.nav-sample a {{ color: var(--text-muted, #666); text-decoration: none; font-size: 0.875rem; padding: 0.25rem 0; }}
.nav-sample a:hover {{ color: var(--primary, #0066ff); }}
.nav-sample a.active {{ color: var(--primary, #0066ff); font-weight: 600; border-bottom: 2px solid var(--primary, #0066ff); }}

/* Badge */
.badge {{ display: inline-flex; align-items: center; padding: 0.125rem 0.5rem; font-size: 0.75rem; border-radius: 999px; background: color-mix(in srgb, var(--primary, #0066ff) 10%, transparent); color: var(--primary, #0066ff); font-weight: 500; }}
.badge-success {{ background: color-mix(in srgb, var(--success, #22c55e) 10%, transparent); color: var(--success, #22c55e); }}
.badge-warning {{ background: color-mix(in srgb, var(--warning, #f59e0b) 10%, transparent); color: var(--warning, #f59e0b); }}
.badge-error {{ background: color-mix(in srgb, var(--danger, #ef4444) 10%, transparent); color: var(--danger, #ef4444); }}
</style>
</head>
<body>
<div class="preview-header">
<h1>{title}</h1>
<div class="preview-controls">
<button onclick="setBreakpoint('mobile')">375px</button>
<button onclick="setBreakpoint('tablet')">768px</button>
<button class="active" onclick="setBreakpoint('desktop')">1024px</button>
<button onclick="setBreakpoint('full')">Full</button>
<button onclick="toggleTheme(this)">🌙 Dark</button>
</div>
</div>
<div class="preview-content" id="previewContent">
{content_html}
</div>
<script>
function setBreakpoint(size) {{
    const content = document.getElementById('previewContent');
    document.querySelectorAll('.preview-controls button').forEach(b => b.classList.remove('active'));
    event.target.classList.add('active');
    const sizes = {{ mobile: '375px', tablet: '768px', desktop: '1024px', full: '100%' }};
    content.style.maxWidth = sizes[size] || '100%';
}}
function toggleTheme(btn) {{
    document.documentElement.classList.toggle('dark');
    btn.textContent = document.documentElement.classList.contains('dark') ? '☀️ Light' : '🌙 Dark';
}}
</script>
</body>
</html>"""


def generate_root_vars(tokens: dict) -> str:
    vars_map = {
        "--primary": tokens.get("primary", tokens.get("primary-500", "#0066ff")),
        "--danger": tokens.get("danger", tokens.get("red-500", "#ef4444")),
        "--success": tokens.get("success", tokens.get("green-500", "#22c55e")),
        "--warning": tokens.get("warning", tokens.get("amber-500", "#f59e0b")),
        "--surface-default": tokens.get("surface-default", tokens.get("background", "#ffffff")),
        "--surface-card": tokens.get("surface-card", tokens.get("surface-elevated", "#ffffff")),
        "--surface-header": tokens.get("surface-header", tokens.get("surface-nav", "#ffffff")),
        "--surface-hover": "#f5f5f5",
        "--text-default": tokens.get("text-default", tokens.get("text-primary", "#111111")),
        "--text-muted": tokens.get("text-muted", tokens.get("text-secondary", "#666666")),
        "--border-default": tokens.get("border-default", tokens.get("border", "#dddddd")),
        "--border-subtle": "#eeeeee",
        "--radius-sm": tokens.get("radius-sm", tokens.get("rounded-sm", "6px")),
        "--radius-md": tokens.get("radius-md", tokens.get("rounded-md", "8px")),
        "--radius-lg": tokens.get("radius-lg", tokens.get("rounded-lg", "12px")),
        "--spacing-md": tokens.get("spacing-md", tokens.get("spacing-4", "1rem")),
        "--spacing-lg": tokens.get("spacing-lg", tokens.get("spacing-6", "1.5rem")),
        "--spacing-section": tokens.get("spacing-section", tokens.get("spacing-16", "4rem")),
        "--font-body": tokens.get("font-body", tokens.get("fontFamily-body", "system-ui")),
        "--font-size-body": tokens.get("fontSize-body", tokens.get("font-size-body", "0.875rem")),
        "--shadow-card": tokens.get("shadow-card", tokens.get("shadow-md", "0 1px 3px rgba(0,0,0,0.1)")),
    }
    return "\n".join(f"    {k}: {v};" for k, v in vars_map.items())


def generate_content_html() -> str:
    return """<div class="section">
  <div class="section-title">Navigation</div>
  <div class="component-card full">
    <ul class="nav-sample">
      <li><a href="#" class="active">Dashboard</a></li>
      <li><a href="#">Projects</a></li>
      <li><a href="#">Settings</a></li>
      <li><a href="#">Help</a></li>
    </ul>
  </div>
</div>

<div class="section">
  <div class="section-title">Buttons</div>
  <div class="component-card">
    <div class="component-row">
      <button class="btn btn-primary">Primary</button>
      <button class="btn btn-secondary">Secondary</button>
      <button class="btn btn-ghost">Ghost</button>
      <button class="btn btn-danger">Danger</button>
      <button class="btn btn-primary" disabled>Disabled</button>
    </div>
    <div class="component-row" style="margin-top:1rem;">
      <button class="btn btn-primary btn-sm">Small</button>
      <button class="btn btn-primary">Default</button>
      <button class="btn btn-primary btn-lg">Large</button>
    </div>
  </div>
</div>

<div class="section">
  <div class="section-title">Cards</div>
  <div class="component-row">
    <div class="card-sample" style="flex:1;min-width:200px;">
      <h3 style="margin-bottom:0.5rem;font-size:1rem;">Card Title</h3>
      <p style="font-size:0.875rem;color:var(--text-muted);">This is a sample card with some content inside.</p>
    </div>
    <div class="card-sample" style="flex:1;min-width:200px;">
      <h3 style="margin-bottom:0.5rem;font-size:1rem;">Another Card</h3>
      <p style="font-size:0.875rem;color:var(--text-muted);">Cards have consistent styling across the project.</p>
    </div>
  </div>
</div>

<div class="section">
  <div class="section-title">Form Elements</div>
  <div class="component-card full">
    <div class="component-row">
      <input class="input" placeholder="Default input" />
      <input class="input" placeholder="Focused input" style="border-color:var(--primary);box-shadow:0 0 0 3px color-mix(in srgb, var(--primary) 20%, transparent);" />
      <input class="input" placeholder="Disabled" disabled />
    </div>
  </div>
</div>

<div class="section">
  <div class="section-title">Badges</div>
  <div class="component-card">
    <div class="component-row">
      <span class="badge">Default</span>
      <span class="badge badge-success">Success</span>
      <span class="badge badge-warning">Warning</span>
      <span class="badge badge-error">Error</span>
    </div>
  </div>
</div>"""


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Generate composite preview HTML")
    parser.add_argument("--tokens", required=True, help="Path to resolved tokens JSON")
    parser.add_argument("--spec", default="", help="Path to interaction-spec.md")
    parser.add_argument("--output", required=True, help="Output HTML path")
    parser.add_argument("--title", default="Project", help="Project title")
    args = parser.parse_args()

    tokens_data = json.loads(Path(args.tokens).read_text())
    tokens = tokens_data.get("tokens", tokens_data)

    root_vars = generate_root_vars(tokens)
    content_html = generate_content_html()

    html = TEMPLATE.format(
        title=args.title,
        root_vars=root_vars,
        content_html=content_html,
    )

    Path(args.output).write_text(html, encoding="utf-8")
    print(f"Composite preview written to {args.output}")


if __name__ == "__main__":
    main()
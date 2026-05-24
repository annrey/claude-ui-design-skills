#!/usr/bin/env python3
"""
generate_interaction_spec.py
Generates state machine and interaction spec from requirements.md
"""

import json
import re
import sys
from pathlib import Path


def parse_requirements(path: str) -> dict:
    text = Path(path).read_text()
    spec = {}

    state_section = re.search(r"## 4\. State Matrix\n(.*?)(?=\n## \d)", text, re.DOTALL)
    if state_section:
        spec["state_matrix"] = state_section.group(1).strip()

    flow_section = re.search(r"## 3\. Interaction Flow\n(.*?)(?=\n## \d)", text, re.DOTALL)
    if flow_section:
        spec["flow"] = flow_section.group(1).strip()

    transition_section = re.search(r"## 5\. Transitions & Animations\n(.*?)(?=\n## \d)", text, re.DOTALL)
    if transition_section:
        spec["transitions"] = transition_section.group(1).strip()

    return spec


def generate_state_machine(spec: dict) -> str:
    lines = []
    lines.append("# Interaction Specification\n")
    lines.append("## 1. State Machines\n")

    if "state_matrix" in spec:
        lines.append("### Component States\n")
        lines.append("```mermaid\nstateDiagram-v2\n")
        matrix = spec["state_matrix"]
        for row in matrix.split("\n"):
            row = row.strip()
            if row.startswith("|") and not row.startswith("|---"):
                cols = [c.strip() for c in row.strip(" |").split("|")]
                if cols and cols[0] not in ("Element", ""):
                    element = cols[0]
                    lines.append(f"    state {element.replace(' ', '_')} {{\n")
                    for i, state in enumerate(["default", "hover", "active", "disabled", "loading", "error", "success"]):
                        if i + 1 < len(cols) and cols[i + 1].strip():
                            lines.append(f"        {state}\n")
                    lines.append("    }\n")
        lines.append("```\n")

    if "transitions" in spec:
        lines.append("\n## 2. State Transition Table\n")
        lines.append("| Current State | Trigger Event | Condition | Next State | Animation | Duration |\n")
        lines.append("|---|---|---|---|---|---|\n")

    lines.append("\n## 3. Micro-interaction Library\n")
    lines.append("| Element | Interaction | CSS Property | Duration | Easing |\n")
    lines.append("|---|---|---|---|---|\n")

    lines.append("\n## 4. Timing & Sequencing\n")
    lines.append("- Entrance animations: [stagger, delay, duration]\n")
    lines.append("- Exit animations: [description]\n")
    lines.append("- Loading skeletons: [visibility and transition]\n")

    return "\n".join(lines)


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Generate interaction spec")
    parser.add_argument("--input", required=True, help="Path to requirements.md")
    parser.add_argument("--output", required=True, help="Path for output interaction-spec.md")
    args = parser.parse_args()

    spec = parse_requirements(args.input)
    markdown = generate_state_machine(spec)
    Path(args.output).write_text(markdown)
    print(f"Written to {args.output}")


if __name__ == "__main__":
    main()
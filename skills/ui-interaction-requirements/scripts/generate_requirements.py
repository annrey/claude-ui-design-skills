#!/usr/bin/env python3
"""
generate_requirements.py
Validates interview responses and generates formatted requirements.md
"""

import json
import sys
from pathlib import Path

DEFAULT_TEMPLATE = """# {title} — Interaction Requirements

## 1. Overview
{overview}

## 2. User Roles
- **Primary**: {primary_user}
- **Secondary**: {secondary_user}

## 3. Interaction Flow
{happy_path}

### Alternative Paths
{alternative_paths}

## 4. State Matrix

{element_states}

## 5. Transitions & Animations
{animations}

## 6. Responsive Strategy
{responsive}

## 7. Edge Cases
{edge_cases}

## 8. Accessibility Requirements
{accessibility}

## 9. Acceptance Criteria
{acceptance_criteria}
"""


def validate_responses(data: dict) -> list:
    errors = []
    required = ["title", "overview", "primary_user", "happy_path"]
    for field in required:
        if field not in data or not data[field]:
            errors.append(f"Missing required field: {field}")
    return errors


def generate_markdown(data: dict) -> str:
    errors = validate_responses(data)
    if errors:
        return "## Validation Errors\n" + "\n".join(f"- {e}" for e in errors)

    return DEFAULT_TEMPLATE.format(
        title=data.get("title", "Untitled"),
        overview=data.get("overview", "No overview provided."),
        primary_user=data.get("primary_user", "Not specified"),
        secondary_user=data.get("secondary_user", "None"),
        happy_path=data.get("happy_path", "Not specified"),
        alternative_paths=data.get("alternative_paths", "None documented"),
        element_states=data.get("element_states", "Not documented"),
        animations=data.get("animations", "No animations specified"),
        responsive=data.get("responsive", "Not specified"),
        edge_cases=data.get("edge_cases", "Not documented"),
        accessibility=data.get("accessibility", "Not specified"),
        acceptance_criteria=data.get("acceptance_criteria", "Not defined"),
    )


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Generate requirements.md")
    parser.add_argument("--input", required=True, help="Path to responses JSON")
    parser.add_argument("--output", required=True, help="Path for output requirements.md")
    args = parser.parse_args()

    with open(args.input) as f:
        data = json.load(f)

    markdown = generate_markdown(data)
    Path(args.output).write_text(markdown)
    print(f"Written to {args.output}")


if __name__ == "__main__":
    main()
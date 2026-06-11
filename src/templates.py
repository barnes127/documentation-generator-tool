def format_list(items: list[str]) -> str:
    if not items:
        return "- None provided"

    cleaned_items = [item.strip() for item in items if isinstance(item, str) and item.strip()]
    if not cleaned_items:
        return "- None provided"

    return "\n".join(f"- {item.strip()}" for item in cleaned_items)

def format_section(title: str, content: str) -> str:
    return f"## {title}\n{content.strip() if content.strip() else 'No information provided.'}\n"

def format_value(value: str, fallback: str = "Not provided") -> str:
    if isinstance(value, str) and value.strip():
        return value.strip()
    return fallback

def build_readme(data: dict) -> str:
    return f"""# {format_value(data.get('name',''), 'Untitled Project')}

## Overview
{format_value(data.get('summary',''), 'No summary provided.')}

## Purpose
{format_value(data.get('purpose',''), 'No purpose provided.')}

## Type
{format_value(data.get('type',''), 'Unknown')}

## Version
{format_value(data.get('version',''), '0.0.0')}

## Features
{format_list(data.get('features', []))}

## Inputs
{format_list(data.get('inputs', []))}

## Outputs
{format_list(data.get('outputs', []))}

## Dependencies
{format_list(data.get('dependencies', []))}

## Setup
{format_list(data.get('setup_steps', []))}

## Usage
{format_list(data.get('usage_steps', []))}

## Known Limitations
{format_list(data.get('known_limitations', []))}

## Future Improvements
{format_list(data.get('future_improvements', []))}
"""

def build_project_overview(data: dict) -> str:
    return f"""# Project Overview: {data.get('name', 'Untitled Project')}

## Summary
{format_value(data.get('summary',''), 'No summary provided.')}

## Purpose
{format_value(data.get('purpose',''), 'No purpose provided.')}

## Project Type
{format_value(data.get('type',''), 'Unknown')}

## Core Features
{format_list(data.get('features', []))}

## File Structure
{format_list(data.get('file_structure', []))}

## Dependencies
{format_list(data.get('dependencies', []))}

## Current Limitations
{format_list(data.get('known_limitations', []))}

## Planned Improvements
{format_list(data.get('future_improvements', []))}
"""

def build_technical_spec(data: dict) -> str:
    return f"""# Technical Specification: {data.get('name', 'Untitled Project')}

## Project Metadata
- Name: {format_value(data.get('name',''), 'Untitled Project')}
- Type: {format_value(data.get('type',''), 'Unknown')}
- Version: {format_value(data.get('version',''), '0.0.0')}

## Purpose
{format_value(data.get('purpose',''), 'No purpose provided.')}

## Inputs
{format_list(data.get('inputs', []))}

## Outputs
{format_list(data.get('outputs', []))}

## Setup Steps
{format_list(data.get('setup_steps', []))}

## Usage Steps
{format_list(data.get('usage_steps', []))}

## File Structure
{format_list(data.get('file_structure', []))}

## Dependencies
{format_list(data.get('dependencies', []))}

## Known Limitations
{format_list(data.get('known_limitations', []))}
"""

TEMPLATE_BUILDERS = {
    "readme": build_readme,
    "project_overview": build_project_overview,
    "technical_spec": build_technical_spec,
}

TEMPLATE_OUTPUTS = {
    "readme": "README.md",
    "project_overview": "PROJECT_OVERVIEW.md",
    "technical_spec": "TECHNICAL_SPEC.md",
}

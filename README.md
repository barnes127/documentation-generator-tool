# Documentation Generator Tool

A Python CLI tool that generates structured markdown documentation from JSON project metadata.

## Status

V1 foundation complete.

Current version supports:
- JSON input
- Markdown output
- README generation
- Project overview generation
- Technical spec generation
- Template listing
- Validation
- Automated tests

## Features

- Generate `README.md`
- Generate `PROJECT_OVERVIEW.md`
- Generate `TECHNICAL_SPEC.md`
- Generate all supported templates at once
- Validate required fields before generation
- Catch invalid list-based fields
- List available templates from the CLI

## Project Structure

documentation-generator-tool/
- main.py
- requirements.txt
- examples/
- output/
- src/
- templates/
- tests/
- run_tests.sh

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt


### 6. Usage

```md

## Usage

```bash
python main.py --input examples/sample_project.json --template readme --output output

python main.py --input examples/sample_project.json --template technical_spec --output output

python main.py --input examples/sample_project.json --template project_overview --output output

python main.py --input examples/sample_project.json --template all --output output

python main.py --list-templates


### 7. Example input format

Use a shortened clean JSON example:

```md

## Example Input

```json
{
  "name": "Documentation Generator Tool",
  "type": "CLI Tool",
  "version": "0.1.0",
  "summary": "Generates structured markdown documentation from project metadata.",
  "purpose": "Standardize and automate documentation generation across a local tool ecosystem.",
  "features": [
    "Generate README files",
    "Generate project overview documents",
    "Generate technical spec documents"
  ]
}


### 8. Running tests

Since your helper script is missing, add this section now, then create the script right after.

```md

## Running Tests

```bash
source .venv/bin/activate
python -m pytest tests


### 9. Planned improvements

```md

## Planned Improvements

- GUI frontend
- DOCX export
- PDF export
- Template customization system
- Integration with other tools in the documentation ecosystem

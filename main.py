import json
import sys

from src.cli import parse_args
from src.generator import generate_document
from src.validator import validate_project_data
from src.writer import write_output
from src.templates import TEMPLATE_OUTPUTS


AVAILABLE_TEMPLATES = list(TEMPLATE_OUTPUTS.keys())

def main():
    args = parse_args()

    if args.list_templates:
        print("Available templates:")
        for template_name in AVAILABLE_TEMPLATES:
            print(f"- {template_name}")
        print("- all")
        return

    if not args.input or not args.template:
        print("Error: --input and --template are required unless --list-templates is used.")
        sys.exit(1)

    try:
        with open(args.input, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"Error: Input file not found: {args.input}")
        sys.exit(1)
    except json.JSONDecodeError as exc:
        print(f"Error: Invalid JSON - {exc}")
        sys.exit(1)

    errors = validate_project_data(data)
    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        sys.exit(1)

    if args.template == "all":
        for template_name, filename in TEMPLATE_OUTPUTS.items():
            content = generate_document(data, template_name)
            output_file = write_output(content, args.output, filename)
            print(f"Generated: {output_file}")
    else:
        filename = TEMPLATE_OUTPUTS[args.template]
        content = generate_document(data, args.template)
        output_file = write_output(content, args.output, filename)
        print(f"Documentation generated successfully: {output_file}")


if __name__ == "__main__":
    main()

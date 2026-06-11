import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate markdown documentation from structured project data."
    )

    parser.add_argument(
        "--input",
        required=False,
        help="Path to the input JSON file."
    )

    parser.add_argument(
        "--template",
        required=False,
        choices=["readme", "project_overview","technical_spec","all"],
        help="Template to generate."
    )

    parser.add_argument(
        "--output",
        default="output",
        help="Output directory for generated files."
    )

    parser.add_argument(
        "--list-templates",
        action="store_true",
        help="List available templates and exit."
    )

    return parser.parse_args()

from src.templates import TEMPLATE_BUILDERS

def generate_document(data: dict, template_name: str) -> str:
    if template_name not in TEMPLATE_BUILDERS:
        raise ValueError(f"Unsupported template: {template_name}")

    return TEMPLATE_BUILDERS[template_name](data)

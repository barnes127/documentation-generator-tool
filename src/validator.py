from src.schema import REQUIRED_FIELDS, REQUIRED_STRING_FIELDS, OPTIONAL_LIST_FIELDS


def validate_project_data(data: dict) -> list[str]:
    errors = []

    for field in REQUIRED_FIELDS:
        if field not in data:
            errors.append(f"Missing required field: {field}")
        elif isinstance(data[field], str) and not data[field].strip():
            errors.append(f"Field cannot be empty: {field}")

    for field in REQUIRED_STRING_FIELDS:
        if field in data and not isinstance(data[field], str):
            errors.append(f"Field must be a string: {field}")

    for field in OPTIONAL_LIST_FIELDS:
        if field in data:
            if not isinstance(data[field], list):
                errors.append(f"Field must be a list: {field}")
            else:
                for index, item in enumerate(data[field]):
                    if not isinstance(item, str):
                        errors.append(
                            f"List item must be a string: {field}[{index}]"
                        )
                    elif not item.strip():
                        errors.append(
                            f"List item cannot be empty: {field}[{index}]"
                        )

    return errors

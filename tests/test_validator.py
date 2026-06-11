from src.validator import validate_project_data


def test_validate_project_data_rejects_blank_list_item():
    data = {
        "name": "Doc Tool",
        "type": "CLI Tool",
        "summary": "Generates docs.",
        "purpose": "Automate documentation.",
        "features": ["README generation", "   "],
    }

    errors = validate_project_data(data)

    assert "List item cannot be empty: features[1]" in errors

def test_validate_project_data_rejects_empty_required_string():
    data = {
        "name": "",
        "type": "CLI Tool",
        "summary": "Generates docs.",
        "purpose": "Automate documentation.",
    }

    errors = validate_project_data(data)

    assert "Field cannot be empty: name" in errors

def test_validate_project_data_with_valid_input():
    data = {
        "name": "Doc Tool",
        "type": "CLI Tool",
        "summary": "Generates docs.",
        "purpose": "Automate documentation.",
        "features": ["README generation"],
    }

    errors = validate_project_data(data)

    assert errors == []


def test_validate_project_data_missing_required_field():
    data = {
        "name": "Doc Tool",
        "type": "CLI Tool",
        "summary": "Generates docs.",
    }

    errors = validate_project_data(data)

    assert "Missing required field: purpose" in errors


def test_validate_project_data_rejects_non_list_field():
    data = {
        "name": "Doc Tool",
        "type": "CLI Tool",
        "summary": "Generates docs.",
        "purpose": "Automate documentation.",
        "features": "not a list",
    }

    errors = validate_project_data(data)

    assert "Field must be a list: features" in errors

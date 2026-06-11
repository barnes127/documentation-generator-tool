import pytest
from src.generator import generate_document


def test_generate_document_unsupported_template():
    data = {
        "name": "Doc Tool",
        "type": "CLI Tool",
        "summary": "Generates docs.",
        "purpose": "Automate documentation.",
    }

    with pytest.raises(ValueError, match="Unsupported template"):
        generate_document(data, "not_real")

def test_generate_readme():
    data = {
        "name": "Doc Tool",
        "type": "CLI Tool",
        "summary": "Generates docs.",
        "purpose": "Automate documentation.",
    }

    content = generate_document(data, "readme")

    assert "# Doc Tool" in content
    assert "## Overview" in content
    assert "Generates docs." in content


def test_generate_project_overview():
    data = {
        "name": "Doc Tool",
        "type": "CLI Tool",
        "summary": "Generates docs.",
        "purpose": "Automate documentation.",
    }

    content = generate_document(data, "project_overview")

    assert "# Project Overview: Doc Tool" in content
    assert "## Summary" in content


def test_generate_technical_spec():
    data = {
        "name": "Doc Tool",
        "type": "CLI Tool",
        "summary": "Generates docs.",
        "purpose": "Automate documentation.",
        "version": "0.1.0",
    }

    content = generate_document(data, "technical_spec")

    assert "# Technical Specification: Doc Tool" in content
    assert "- Version: 0.1.0" in content

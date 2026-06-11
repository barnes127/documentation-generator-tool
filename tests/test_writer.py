from pathlib import Path

from src.writer import write_output


def test_write_output_creates_file(tmp_path):
    content = "# Test Document"
    output_dir = tmp_path / "output"

    file_path = write_output(content, str(output_dir), "README.md")

    assert file_path.exists()
    assert file_path.name == "README.md"
    assert file_path.read_text(encoding="utf-8") == content

from pathlib import Path


def write_output(content: str, output_dir: str, filename: str) -> Path:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    file_path = output_path / filename
    file_path.write_text(content, encoding="utf-8")

    return file_path

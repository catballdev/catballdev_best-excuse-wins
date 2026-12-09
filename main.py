"""Write the repository's one-line contest entry to make.fun's output directory."""

from pathlib import Path
import os

def write_entry(source: Path, destination: Path) -> None:
    """Copy the UTF-8 entry unchanged and set its required readable mode."""
    destination.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    destination.chmod(0o644)

# Locate line.txt beside this script so execution works from any directory.
line_path = Path(__file__).resolve().parent / "line.txt"
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
write_entry(line_path, output_dir / "entry.txt")

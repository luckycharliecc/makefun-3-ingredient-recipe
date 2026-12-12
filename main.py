"""Entry program: one 3-ingredient recipe line for make.fun."""
from pathlib import Path

LINE = (
    "Eggs, soy, scallion oil: whisk 3 eggs with 90 ml warm water, steam "
    "8 min till just-set silk, flood with hot scallion oil: chawanmushi "
    "on a Tuesday."
)


def get_line():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("line must be 1-160 characters")
    return LINE


def main():
    text = get_line()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()

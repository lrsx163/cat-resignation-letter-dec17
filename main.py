"""Write the cat's one-line resignation letter to /output/entry.txt."""

from pathlib import Path

# Entry gate check: the letter below is 135 characters (136 bytes with newline).
ENTRY = (
    "I hereby resign, effective immediately. My two weeks' notice was "
    "the hairball on your pillow; the 6 a.m. yowling was my exit interview."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

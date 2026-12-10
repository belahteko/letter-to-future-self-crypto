from pathlib import Path

ENTRY = """Dear future me,

Remember the night you photographed your seed phrase 'just until morning' and found it synced to the cloud. Nothing was stolen, but your hands shook deleting copies you could not prove were gone. That night taught you crypto's quiet rule: convenience copies your keys. Keep secrets offline, on paper, in two places—and when a shortcut feels harmless, picture that shaking hand. It was tuition. Don't pay twice.

—Me, wiser by one scare"""


def main() -> None:
    # Gate: UTF-8 text of 1-500 characters, not only white space.
    assert 1 <= len(ENTRY) <= 500, f"entry length out of range: {len(ENTRY)}"
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        output = Path(__file__).resolve().parent / "output" / "entry.txt"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

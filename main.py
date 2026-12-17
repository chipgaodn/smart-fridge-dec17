"""Smart fridge group-chat line: fourth 2 AM door opening."""

from pathlib import Path

ENTRY = (
    "Fourth 2 AM visit: you ate shredded cheese in my glow, closed me, "
    "and came back 40 seconds later hoping I'd restocked."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()

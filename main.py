"""Cold Brew Concentrate entry: write one recipe line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Stir 100g coarse (sea-salt) coffee into 800g room-temp water; "
    "cover jar, steep 16h; filter twice. Secret: never squeeze "
    "grounds—that's the bitterness. Serve 1:2 with water."
)


def main() -> None:
    # Gate self-check: one line, 1-180 chars incl. newline, all parts present.
    assert "\n" not in LINE and 1 <= len(LINE) + 1 <= 180 and LINE.strip()
    for part in ("100g", "800g", "coarse", "16h", "1:2", "Secret:"):
        assert part in LINE, part
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

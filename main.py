"""Cold Brew Concentrate entry: write one recipe line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Stir 100g coarse (sea-salt) coffee into 800g room-temp water; "
    "cover jar, steep 16h; filter twice. Secret: never squeeze "
    "grounds—that's the bitterness. Serve 1:2 with water."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

from pathlib import Path

ENTRY = (
    "You said 'last bite' four bites ago, so now we both know words are pretend "
    "— and 'bedtime' is just a word too."
)


def main() -> None:
    destination = Path("/output") / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()

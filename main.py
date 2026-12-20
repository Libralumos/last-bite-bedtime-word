from pathlib import Path

LINE = "You said 'last bite' four bites ago, so now we both know words are pretend — and 'bedtime' is just a word too."


def main() -> None:
    output_path = Path("/output") / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()

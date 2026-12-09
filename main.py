from pathlib import Path

REVIEW = (
    "Recommended: sells sunlit hours to people he resents, "
    "pays half his catch for a window he never uses, "
    "courts mates who never groom back, "
    "and is finally too defeated to disturb my nap."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()

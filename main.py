import os
import sys

TEXT = (
    "Did you eat? Don't say yes, I can hear the fridge is closed. There's rice, "
    "there's egg, there's Sunday's chicken, who are you saving it for, the "
    "neighbour? Eat. Call your sister, she also doesn't eat."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT.strip())


if __name__ == "__main__":
    main()

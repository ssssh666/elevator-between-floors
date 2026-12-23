"""One line: the elevator explains itself, and it kept receipts."""

import os

LINE = "I stopped between floors because the man in 7B pressed every button, then asked why I was taking so long—this is my performance review."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

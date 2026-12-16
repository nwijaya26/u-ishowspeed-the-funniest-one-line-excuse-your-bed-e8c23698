import os

LINE = (
    "I wrapped you in a warm blanket cocoon, pillow under your chin, "
    "alarm snoozed twice: emerge now and you're not a butterfly, "
    "you're a moth with a Monday."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

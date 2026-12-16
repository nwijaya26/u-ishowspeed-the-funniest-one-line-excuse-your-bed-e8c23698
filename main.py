import os

LINE = (
    "I'd let you up, but the sleep-paralysis demon is sitting on your "
    "warm duvet, hugging the pillow, asking for five more minutes "
    "— and he's still less scary than Monday."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

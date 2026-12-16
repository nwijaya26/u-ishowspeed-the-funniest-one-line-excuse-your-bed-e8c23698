import os

LINE = (
    "I counted 99 sheep over my headboard at 3:47 a.m.; 98 landed, "
    "so nobody gets up until sheep 99 turns up."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

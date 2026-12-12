import os

# One loading-screen tip for surviving adult life, written for the judge.
TIP = (
    "Tip: Rent is a monthly boss fight with no loot drops, "
    "and the tutorial never explains where your salary went."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TIP + "\n")
    print(TIP)


if __name__ == "__main__":
    main()

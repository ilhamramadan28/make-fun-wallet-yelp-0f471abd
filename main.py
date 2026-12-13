import os

LINE = (
    "★☆☆☆☆ Would not recommend: at 2:13 a.m. he made me fund a $47 "
    "'emergency' ramen-kit subscription, still pays for a meditation app "
    "unopened since March, and treats me like an ATM with feelings."
)


def main():
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

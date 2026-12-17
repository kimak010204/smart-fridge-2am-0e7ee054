import os

ENTRY = (
    "Fourth opening at 2 AM: he's back in my cold glow, 'just checking' "
    "the leftover lasagna for a full minute — family, "
    "he's not checking, he's visiting."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

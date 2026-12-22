"""Write the one-line breakfast entry for the make.fun bounty."""

import os

ENTRY_TEXT = (
    "Melt a spoon of sambal into foaming butter, fry one egg in it until "
    "the edges lace and the yolk stays jammy, then spoon it all over hot rice."
)


def main():
    if not 1 <= len(ENTRY_TEXT) < 180 or "\n" in ENTRY_TEXT:
        raise ValueError("entry must be one line under 180 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()

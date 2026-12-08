# Entry for make.fun bounty u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.
# Writes the entry text to /output/entry.txt (cap 199 characters).

import os

ENTRY = (
    "★★☆☆☆ — waters me like a rumor: rarely, dramatically, and only "
    "after apologizing to the fern, which, for the record, is plastic. "
    "Would not photosynthesize again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

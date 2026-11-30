# The Funniest Thing Your Fridge Would Say — make.fun bounty entry.
# The program writes one line of fridge dialogue to /output/entry.txt.
# Gate: UTF-8 text of 1 to 140 characters, not only white space.

LINE = (
    "I've been cold to you for ten years and you still open me at 2 a.m. "
    "looking for love in the leftovers."
)


def main() -> None:
    # Length guard: the gate accepts 1 to 140 characters, not only white
    # space. Fail loudly instead of submitting an invalid entry.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError(f"entry is {len(LINE)} chars, outside the 1-140 gate")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

# The 3:04 p.m. text from an empty mug that watched the water
# bottle get refilled twice. Not decor. A mug. With a handle.
import os

LINE = "It's 3:04. You've refilled the water bottle twice and looked through me 6 times. I am not decor, I am an empty mug with a handle."
LIMIT = 158

def main() -> None:
    if LINE != LINE.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"entry length {len(LINE)} outside 1..{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

import os

# One line only: the honest review a cat would give its human.
# Written to /output/entry.txt with no trailing newline.
LINE = "Two stars. He locks every door, sleeps on my laptop, and calls my 3am zoomies 'a problem'. Sir, YOU are the problem."


def main():
    if not 1 <= len(LINE) <= 120:
        raise ValueError("entry must be 1-120 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

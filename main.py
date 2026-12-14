"""Phone battery at three percent: one line, printed and saved."""


LINE = (
    "Three percent left, and you're using my flashlight to find "
    "the charger that's been warming under your thigh since lunch."
)


def save_best_effort(path, line):
    """Write the line to path, ignoring any filesystem failure."""
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        pass


def main():
    save_best_effort("/output/entry.txt", LINE)
    save_best_effort("entry.txt", LINE)
    print(LINE)


if __name__ == "__main__":
    main()

"""A tiny holiday, rendered from a small ritual description."""

from pathlib import Path


class HolidayRitual:
    """Describe one miniature celebration and render it as a single line."""

    def __init__(self, name, props, actions):
        self.name = name
        self.props = list(props)
        self.actions = list(actions)

    def render(self):
        joined = ", ".join(self.actions[:-1])
        line = f"{self.name}: {joined}, and {self.actions[-1]}."
        return line


def build_holiday():
    details = {
        "name": "Houseplant Birthday",
        "props": ["one candle", "its pot"],
        "actions": [
            "put one candle in its pot",
            "sing quietly",
            "water the guest of honor before yourself",
        ],
    }
    return HolidayRitual(**details)


def validate(text):
    if not text or "\n" in text:
        raise ValueError("entry must be one non-empty line")
    if len(text) > 240:
        raise ValueError("entry is too long")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    return text


def save(text):
    targets = [Path("/output/entry.txt"), Path("output/entry.txt")]
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt")


def main():
    entry = validate(build_holiday().render())
    save(entry)
    print(entry)


if __name__ == "__main__":
    main()

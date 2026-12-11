"""One-line Yelp review of living with my human, written by the dog."""

import os


def scene() -> str:
    """The specific late-night scene the review is built around."""
    return (
        "At 2:13 a.m., third night this week, he cries into my neck, "
        "calls me Dr. Biscuit, and pays in 3 cheese cubes"
    )


def verdict() -> str:
    """Complaint and the reason I stay, in dog logic."""
    return "unpaid therapy, elite snacks, terrible hours"


def punchline() -> str:
    """Star rating and the decision to come back anyway."""
    return "4 stars. Renewing my lease anyway."


def review() -> str:
    return f"{scene()} — {verdict()}. {punchline()}"


def main() -> None:
    line = review()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()

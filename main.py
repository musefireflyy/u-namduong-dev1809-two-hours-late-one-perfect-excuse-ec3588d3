"""Two Hours Late, One Perfect Excuse.

Writes one short text message to /output/entry.txt: the excuse a person
fires off to their boss after waking up two hours late.
"""

import os

MESSAGE = (
    "Boss, sorry: I dreamed I was already at work, presented beautifully, "
    "then woke up two hours late. Real me is sprinting in now."
)


def check_message(text: str) -> str:
    words = text.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"message must be 1-25 words, got {len(words)}")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"message must be 1-180 characters, got {len(text)}")
    return text


def main() -> None:
    message = check_message(MESSAGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(message)


if __name__ == "__main__":
    main()

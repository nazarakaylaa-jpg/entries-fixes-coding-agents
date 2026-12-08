#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets the broken verification loop:
agents declaring work done without ever running the tests.
"""

SENTENCE = (
    "Before claiming a task done, run the project's tests and quote "
    "the result; never report success you did not observe."
)


def main() -> None:
    import os

    # Self-check against the competition gate: 1-200 UTF-8 characters,
    # not only whitespace. Fail loudly instead of shipping an invalid entry.
    text = SENTENCE
    assert 1 <= len(text) <= 200, f"sentence is {len(text)} chars, must be 1-200"
    assert text.strip(), "sentence must not be only whitespace"
    assert text == text.strip(), "sentence must not start/end with whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

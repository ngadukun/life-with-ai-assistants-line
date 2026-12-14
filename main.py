"""Daily life with an AI assistant, in one line.

Angle: skip the usual hallucination jokes and go for the quieter,
more recognisable reversal — the tool that was meant to save time
has quietly turned its owner into an unpaid editor working nights.
The midnight detail is what makes the reversal land.
"""

import os

LIMIT = 140
PROMISE = "My AI assistant was supposed to save me time,"
REALITY = "yet somehow I'm now proofreading a machine's homework at midnight."


def one_liner() -> str:
    text = " ".join((PROMISE, REALITY))
    if len(text) > LIMIT:
        raise SystemExit(f"entry too long: {len(text)} > {LIMIT}")
    return text


def save() -> None:
    script_dir = os.path.dirname(os.path.realpath(__file__))
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", script_dir)
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(one_liner())


if __name__ == "__main__":
    save()

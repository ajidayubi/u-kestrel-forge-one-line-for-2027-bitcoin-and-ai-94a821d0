#!/usr/bin/env python3
"""Write one honest, checkable 2027 prediction about Bitcoin and AI agents.

The forecast, in prose: agents that pay each other need a stable unit of
account for small, frequent payments, so dollar stablecoins should take
most of that flow; Bitcoin's stronger role is the scarce reserve asset an
agent treasury holds rather than spends. Confidence is stated plainly at
65%, the claim carries a date (Dec 2027) and a threshold (over half of
agent-to-agent payments), so the end of 2027 can prove it right or wrong.
"""

import os

ENTRY = (
    "65% confident: by Dec 2027 over half of AI-agent-to-agent payments "
    "will settle in stablecoins, not BTC \u2014 Bitcoin will be the "
    "treasury agents hold, not the cash they spend."
)


def validate(text):
    """Check the gate rules and the forecast's own promises."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip as UTF-8")
    for needed in ("65% confident", "Dec 2027", "over half",
                   "stablecoins", "Bitcoin", "AI-agent"):
        if needed not in text:
            raise ValueError("entry is missing: " + needed)
    return text


def output_path():
    """Prefer the grader's /output, fall back to the working directory."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    text = validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != text:
        raise RuntimeError("written entry does not match the forecast")
    print(text)
    print("chars:", len(text), "words:", len(text.split()), "->", path)


if __name__ == "__main__":
    main()

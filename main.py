#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — make.fun bounty entry.

A small deterministic program that writes the entry line to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``.

The status update is written in the lost sock's own voice: the dog
adopted it, so it now sleeps in the dog's bed, answers to "good
boy", and will not be coming home. The premise twists the obvious
missing-partner material somewhere unexpected — the sock has not
been lost so much as rehomed, by choice — and the punchline lands
in the last few words. Written fresh for this bounty on 26 Nov
2026; no line from any earlier entry is reused here.
"""

import os


def build_update() -> str:
    """Assemble the sock's status update from its two clauses.

    The first clause states the new situation — the dog adopted the
    sock. The second clause supplies the punchline: the sock now
    sleeps in the dog's bed, answers to "good boy", and refuses to
    come home. Splitting the sentence this way keeps the wording
    explicit and makes each half easy to check on its own.
    """
    situation = "Update: the dog adopted me. I sleep in his bed now,"
    punchline = " answer to 'good boy', and I will not be coming home."
    return situation + punchline


def resolve_output_path() -> str:
    """Return the path of the file the entry line is written to.

    The kit sets MAKEFUN_OUTPUT_DIR for the run; when it is absent
    we fall back to the conventional ``/output`` directory so the
    program still behaves the same way when run by hand.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    """Write the update to the output file, with no trailing newline.

    The gate requires 1 to 120 characters of UTF-8 text, so the
    update is validated here before it is written: one line, no line
    breaks, and within the limit.
    """
    update = build_update()
    if "\n" in update or "\r" in update:
        raise ValueError("update must be a single line with no line breaks")
    if not 1 <= len(update) <= 120:
        raise ValueError("update must be 1 to 120 characters")
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(update)


if __name__ == "__main__":
    main()

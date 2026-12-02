#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one deadpan museum wall card (a single sentence, 171 characters)
to /output/entry.txt. The object is a 2026 smoke detector: the joke is the
inversion between what it screamed at (toast) and what it ignored (fire),
closed by the flat curatorial detail of the fresh January battery.

Tournament: 15 candidates self-judged head-to-head on the published brief
(wit, specificity, deadpan realism, economy); the smoke detector beat the
toaster finalist 3-2 on joke strength and the January-battery closer, and
beat the strongest visible field entries (drip coffee machine, one-button
rice cooker, sofa-cushion remote) on freshness of object and joke strength.
"""

import os

ENTRY = (
    "Smoke detector, 2026: a ceiling disc that screamed whenever toast "
    "browned and fell silent during actual fires, yet was dutifully fitted "
    "with a fresh battery every January."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    # Verify the file holds exactly the entry: no trailing newline, no drift.
    with open("/output/entry.txt", "r", encoding="utf-8") as fh:
        assert fh.read() == text, "written entry differs from ENTRY"


if __name__ == "__main__":
    main()

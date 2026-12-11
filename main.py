# SPDX-License-Identifier: MIT
"""Write the Letter Friend redo10 entry to /output/entry.txt.

One short spoken letter: you bought because the tipster sounded sure,
not because you checked the price, then one kept lesson -- text me the
price and the date whenever I tip -- ending on the recovery-form plain
words.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Dear love, you bought it because I sounded sure, not because the price made sense. I still hear myself at the bus stop: 'get in now.' You did. Down by Friday. I have replayed that twice and hated hearing my own voice back. You weren't daft for trusting me. I just should never have tipped without the date. So cut me off unless I text you the price and the date together. Then buy or pass on your head, not my voice. Send me the recovery-form plain words when you are ready."
)
assert 1 <= len(ENTRY_TEXT) <= 700 and ENTRY_TEXT.strip() == ENTRY_TEXT

def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()

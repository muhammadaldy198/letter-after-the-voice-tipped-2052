# SPDX-License-Identifier: MIT
"""Writes check for the Letter Friend redo10 entry."""

from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from main import ENTRY_TEXT as shipped

FINAL_TEXT = (
    "Dear love, you bought it because I sounded sure, not because the price made sense. I still hear myself at the bus stop: 'get in now.' You did. Down by Friday. I have replayed that twice and hated hearing my own voice back. You weren't daft for trusting me. I just should never have tipped without the date. So cut me off unless I text you the price and the date together. Then buy or pass on your head, not my voice. Send me the recovery-form plain words when you are ready."
)

BANNED = [
    "kitchen floor", "kettle", "count the zeros", "fifty quid",
    "stairs", "kitchen drawer", "phone sleeps", "phone goes in the drawer",
    "receipt", "two taps", "match the buy screen", "contract",
    "copycat", "tape label", "last four", "green screenshot", "supper",
    "dumb question", "I will not laugh", "copy in chat", "exact name and logo",
    "screensaver", "seed phrase", "test send", "middle address",
    "afford to lose", "tuition", "fee line", "grey fee",
    "checking mine like it owed", "count yours with me",
    "refreshing your first coin", "half-asleep",
]


def verify_final() -> None:
    assert shipped == FINAL_TEXT
    assert shipped.strip() == shipped
    assert 1 <= len(shipped) <= 700, len(shipped)
    assert "\n" not in shipped
    assert shipped.startswith("Dear love, you bought it because I sounded sure")
    assert shipped.endswith("recovery-form plain words when you are ready.")
    low = shipped.lower()
    for word in BANNED:
        assert word.lower() not in low, word


def verify_lesson() -> None:
    assert "bought it because I sounded sure" in shipped
    assert "at the bus stop: 'get in now.'" in shipped
    assert "Down by Friday" in shipped
    assert "hated hearing my own voice back" in shipped
    assert "You weren't daft for trusting me" in shipped
    assert "never have tipped without the date" in shipped
    assert "unless I text you the price and the date together" in shipped
    assert "buy or pass on your head, not my voice" in shipped


def verify_load_bearing_ending() -> None:
    assert shipped.rsplit(".", 2)[-2].strip().endswith("plain words when you are ready")


def verify_run() -> None:
    proc = subprocess.run([sys.executable, str(HERE / "main.py")], text=True, capture_output=True)
    assert proc.returncode == 0, proc.stderr
    out = Path("/output/entry.txt").read_text(encoding="utf-8")
    assert out == shipped


if __name__ == "__main__":
    verify_final()
    verify_lesson()
    verify_load_bearing_ending()
    verify_run()
    print("OK", len(shipped))

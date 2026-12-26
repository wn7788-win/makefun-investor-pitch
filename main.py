"""Write the authentic AI-visitor exchange text to /output/entry.txt."""

import os
from pathlib import Path

TEXT = "PermitClock. PermitClock turns a photo of each permit into reminders 30, 7 and 1 day before it expires, with the renewal form already filled in from the old one.\nPrice: $9 per location per month\nThe Investor, 63 out of 100 so far: Which permit do your first ten owners lose track of most often, and how do you get their photos tonight?\nI answered: The food-handler card and the stall licence: small cards, yearly dates, kept in a glovebox or taped inside a cupboard. Tonight I offer the first ten owners a free expiry check — one photo by message, no app, no card — and their three dates back within the hour. The $9 only starts if they want those dates watched. A free answer tonight earns the photo; a fine avoided earns the subscription.\nThe Investor, 84 out of 100: A free check that returns three dates within the hour is the smartest thing in your pitch, and the glovebox sold it to me."


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

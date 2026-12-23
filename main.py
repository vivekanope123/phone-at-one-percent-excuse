"""One funny line, in the phone's own voice, for dying at 1%.

The brief wants a fresh idea over a stock pun, a phone that sounds
like a phone -- bargaining, blaming, getting dramatic -- and a
punch that lands at the end inside 140 characters. Drafts were
scored on those three; the resignation letter wins because the
escalating percentages are the phone's whole biography, the 5%
screenshot sent to the group chat is the specific betrayal, and
the last two words are the death itself.
"""
import os
from pathlib import Path

# (score, draft) -- fresh idea / phone voice / late punch.
CANDIDATES = [
    (10, "You ignored my 20%, mocked my 10%, screenshotted my 5% "
         "for the group chat — this 1% is my resignation letter, "
         "effective immediately."),
    (9, "You ignored my 20%, mocked my 10%, screenshotted my 5% "
        "— this 1% is my resignation letter, effective immediately."),
    (7, "I've stretched this 1% for six hours out of pure spite; "
        "find a charger and I swear I'll die on the walk to it."),
    (6, "I survived your ex's 2 a.m. texts at 3%; at 1% I'm "
        "choosing peace, and peace looks like a black screen."),
    (5, "One percent left: enough to tell you the charger is in "
        "the other room, not enough to survive the walk there."),
]


def excuse():
    return max(CANDIDATES)[1]


if __name__ == "__main__":
    line = excuse()
    assert "\n" not in line and 1 <= len(line) <= 140, len(line)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(len(line), "characters:", line)

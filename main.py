"""One-line excuse for oversleeping, written for a head-to-head comedy judge.

Craft notes. The brief rewards a real excuse, a fresh turn, one-reading
landing, concrete detail, and tight wording, so I drafted against the
usual alarm-and-Monday groaning and cut anything that needed a second pass:

- "My cat sat on my face at six, so I assumed we were both staying."
  Cute, but the cat excuse is well worn and the punch is soft.
- "My weighted blanket filed for custody and won until 9:40."
  A fun image, yet custody is a borrowed courtroom joke, not sleep logic.
- "I set three alarms; my body treated them as a relay race."
  Still an alarm joke at heart, which the brief explicitly discounts.
- "I woke at seven, checked the weather, and my bed argued better."
  Pleasant, but it reads as a choice, not an excuse that happened to me.
- "My phone died overnight and took my dignity with it."
  Phone-died is the reheated excuse the headliner has heard twice.
- "Sorry, I dreamed I got up, showered, and left, so my brain clocked
  me in at seven." Winner: the dream does the whole morning routine in
  three concrete verbs, and the twist lands last -- the brain treated a
  dreamed commute as a timesheet entry. Deadpan, specific, one reading,
  and comfortably inside the 120-character gate.
"""

from pathlib import Path

ENTRY = (
    "Sorry, I dreamed I got up, showered, and left, "
    "so my brain clocked me in at seven."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

# Revision note: re-read the overslept excuse and kept the twist as-is,
# since the punchline lands harder when the alibi sounds almost reasonable.

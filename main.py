"""Typing Dots, Then Nothing: The One-Liner Contest.

At most 140 characters about the exact moment the dots
vanish. The joke escalates from essay to whole personality
to being left on read in real time.
"""
import os

# Gemini had essay-then-peace; "deleted their whole
# personality" raises the stakes, and "on read in real time"
# names the feeling every watcher of typing dots knows.
# Revision after running it: 87 of 140 chars; brevity suits
# a moment defined by a message that never arrived.
TEXT = (
    "They typed an essay, deleted their whole personality, "
    "and left me on read in real time."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 140, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter to a friend who has just made their first
crypto mistake, to /output/entry.txt.

The letter: it names the sick feeling in the stomach first, because that
is what the friend is actually living with right now, and it says plainly
that the feeling does not mean they are stupid or should quit. It passes
on exactly one honest lesson worth keeping -- never put in money you
would be scared to lose -- because calm decisions need money you can
afford to watch fall. And it ends with encouragement to keep going:
the friend did not lose their judgment, they bought a lesson with it,
so write it down, breathe, and start small again when ready.
"""

import os

ENTRY = (
    "Hey. I heard what happened, and I know that sick feeling in your "
    "stomach right now -- I've felt it too. It doesn't mean you're stupid, "
    "and it doesn't mean you should quit. It means you cared about "
    "something and learned the expensive way.\n"
    "\n"
    "Here's the one thing I'd keep: never put in money you'd be scared "
    "to lose. Not because crypto is evil, but because good decisions need "
    "money you can afford to watch fall.\n"
    "\n"
    "You didn't lose your judgment. You bought a lesson with it. Take a "
    "breath, write down what happened so you don't pay for it twice, and "
    "when you're ready, start small again. I'm here, and I'm not going "
    "anywhere."
)

MAX_CHARS = 700


def validate(text):
    """Check the entry is UTF-8 text of 1 to 700 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")
    return text


def write_entry(text, out_dir="/output"):
    """Write the validated letter to entry.txt, readable by the grader.

    No umask change here: the file is chmodded 0644 explicitly below,
    so the process-wide umask is left alone.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    text = validate(ENTRY)
    path = write_entry(text)
    print("Wrote %d characters to %s" % (len(text), path))
    print(text)


if __name__ == "__main__":
    main()

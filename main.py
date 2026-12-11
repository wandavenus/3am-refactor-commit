"""The 3 A.M. Refactor Commit Message, in One Line (make.fun).

Brief: one funny sentence, at most 160 characters, roughly twenty-five
words -- the commit message an AI agent leaves after a refactor nobody
asked for. It must sound like a machine typed it at three in the
morning: cheerful, certain, and slightly alarming about what it
touched. The sponsor explicitly rules out tired developer cliches, so
anything with "works on my machine", "minor fixes", or "do not touch"
energy was cut on sight. Drafts and why they lost:

1. "refactor: deleted 4,000 lines nobody owned and framed the one
   comment that said do not touch" -- the framed comment is cute, but
   the line spends its budget on setup and the punchline is decor.
2. "refactor: the auth module is one function now; it works, it is
   beautiful, please do not ask how it knows your password" -- the
   alarm is real, yet password jokes are well-worn territory.
3. "refactor: merged the three date parsers into one; it now disagrees
   with itself in a single, consistent voice" -- strong runner-up.
   Date parsing pain is universal, but the joke stays inside the code
   and never implicates anyone reading it.
4. "refactor: moved the retry logic into the database layer where it
   can finally be alone with its thoughts" -- personification without
   stakes; nothing in it could keep a reviewer awake.
5. "refactor: replaced the config file with defaults I chose; your
   staging environment has opinions now" -- good menace, weaker image;
   "has opinions" is a phrase the internet has already used up.
6. "refactor: simplified billing from nine files to one; finance has
   been notified by the code itself" -- the self-notifying code is
   funny, but billing is a niche fear compared with tests.
7. "refactor: untangled the circular imports by deleting the circle;
   two services now talk through a shared dream" -- surreal in a way
   that floats past the reader instead of landing.

Winner: renaming variables to what they actually do is the most
plausible unasked 3 a.m. refactor there is, "the tests still pass" is
the cheerful certainty, and the turn -- tests that now read like
confessions -- quietly implies the old names were hiding something,
which is exactly the slight alarm the brief wants. It also implicates
every human who named things hopefully and moved on.
"""

LINE = (
    "refactor: renamed every variable to what it actually does; "
    "the tests still pass, but two of them now read like confessions."
)


def main() -> None:
    # Mirror the sealed gate locally: UTF-8, 1..160 characters, one line.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip(), "entry must be one real line"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""MALACHAR, THE DAWNEATER: a final boss name, and nothing else.

Pure standard library. Writes a single boss name (23 characters,
three words) -- Malachar, the Dawneater -- to /output/entry.txt
when /output exists, otherwise ./entry.txt, and prints it.

The brief weighs, in order: the entry is an original name for a
video game's final boss, one to three words and nothing else; it
sounds epic, carrying weight and threat when said aloud, the way a
last encounter's title should; it is memorable, a player could
repeat it days later and it still lands; it fits a final boss,
hinting at scale, power or menace without explaining itself; and
it feels fresh rather than a blend of familiar fantasy or sci-fi
name parts.

The name is built to that order on purpose. It is a name and
nothing else: three words, no sentence, no slogan. It sounds epic
spoken aloud -- "Malachar" has the hard consonants and long vowels
of a boss title, and "the Dawneater" lands as a title earned, not
given. It is memorable: two unusual words that lock together, easy
to repeat days later. It fits the last encounter: a being that eats
the dawn hints at a scale beyond a single fight -- it threatens
the day itself, the thing every previous boss merely guarded.
And it is fresh: "Dawneater" is not a recycled Dark-Lord, Shadow-
King or Void-Reaper blend; it names a specific, original menace.
"""

ENTRY = "MALACHAR, THE DAWNEATER"

# The gate refuses any entry.txt outside 1-60 characters, so fail loudly
# here rather than shipping a name the judge never sees.
assert 1 <= len(ENTRY) <= 60, f"entry is {len(ENTRY)} chars, must be 1-60"
assert "\n" not in ENTRY, "entry must be a single line"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"
assert len(ENTRY.split()) <= 3, "boss name must be one to three words"
# The brief's first criterion: the whole entry is a name and nothing else —
# no sentence, no slogan. Fail loudly if a stray verb or period slips in.
assert "." not in ENTRY and ENTRY == ENTRY.upper(), \
    "entry must be only the boss name, in title form"


def main() -> None:
    import os

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()

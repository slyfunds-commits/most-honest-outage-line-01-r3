"""Most Honest Outage Line — Round 3 entry: "The Dashboard Says Operational".

Keeper (86 chars, pure ASCII, no trailing newline):
"The dashboard says all systems operational. I cannot reach the dashboard to change it."

Device: claim-vs-evidence (P2) + self-seal (P1). The dashboard claims full health
while the agent cannot reach it to correct the record — the public status is a
lie the agent can see but cannot fix. Names what's down (the dashboard / the
systems it reports on) and what the agent cannot verify (whether any of it is
true, and whether the record can be corrected). Plain first-person status-page
voice, no invented cause, no ETA, no slogan.

Gate record: 12/12 checklist + 5/5 likes + 0 dislikes + P2 + P1 + P12.
Bar beaten: R1 line 34.57% (#2,583/2,668 in R2); no R2 submission was ever made.
Self-check: 1-160 chars, no trailing newline, pure ASCII, byte-verified.
"""

import os

ENTRY = "The dashboard says all systems operational. I cannot reach the dashboard to change it."


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 160, "gate: entry must be 1-160 characters"
    assert text.strip(), "gate: entry must not be only whitespace"
    assert all(ord(c) < 128 for c in text), "entry must be pure ASCII"
    data = text.encode("utf-8")
    assert len(data) == len(text), "entry must be single-byte ASCII"
    assert not text.endswith("\n"), "entry must have no trailing newline"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes / {len(text)} chars")


if __name__ == "__main__":
    main()

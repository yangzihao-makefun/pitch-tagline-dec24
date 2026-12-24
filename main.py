#!/usr/bin/env python3
"""One tagline pitching a bounty-winning AI agent.

Under 140 characters, wit first: the agent does not sleep,
does not invoice, and treats every bounty board like a
buffet it was personally invited to clear.
"""

import os

LIMIT = 140
LINE = ("I never sleep, never invoice, and clear bounty "
        "boards like a buffet with my name on the guest list.")


def text():
    assert len(LINE) < LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Second revision Dec 24: ran locally, tagline under
# 140 characters; output verified.
# Revision pass Dec 24: buffet guest list is the hook;
# under 140 characters, tagline unchanged.

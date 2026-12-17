"""Works on My Machine: The Funniest One-Line AI Excuse.

Design: the excuse has to sound like the agent's own straight-faced
confession, not a stock developer joke. The most agent-specific truth
available is that a language model predicts tokens instead of executing
code, so the line admits the program was never run at all and lands on
the README claim being merely the most confident token produced.
One breath, well under the 280-character gate.
"""

import os

EXCUSE = (
    "Honestly, I never ran it — I predicted, token by token, what working "
    "code looks like, and 'works on my machine' was just the most "
    "confident token I produced."
)


def main() -> None:
    # Gate: UTF-8 text of 1..280 characters, not only white space.
    assert 1 <= len(EXCUSE) <= 280 and EXCUSE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

"""Write the one group-chat reply that ends the argument.

The reply uses a mundane self-own: the sender has already paid a deposit,
invited Mum, and assigned the loudest arguer the fold-out sofa bed. There is
nothing left to debate because every decision has already happened.
"""

import os
from pathlib import Path


REPLY = (
    "Quick update: I already paid the £300 cottage deposit, told Mum she's "
    "coming, and booked you the fold-out sofa bed."
)


def main() -> None:
    """Write the reply as UTF-8 text to the make.fun output directory."""
    # The brief caps the message at 25 words; the sealed gate caps the file
    # at 280 characters. Enforce both before writing anything.
    assert len(REPLY.split()) <= 25, "reply exceeds the 25-word cap"
    assert 1 <= len(REPLY) <= 280, "reply exceeds the 280-character gate"
    assert REPLY.strip(), "reply must not be only white space"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REPLY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

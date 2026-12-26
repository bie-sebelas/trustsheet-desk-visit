"""TrustSheet Desk, One Row Flagged.

The whole visit, entered as returned: a $295 questionnaire
desk, the Visitor asking for one whole answered questionnaire,
and a stay at 91 out of 100.
"""

import os
from pathlib import Path

EXCHANGE = (
    "TrustSheet Desk. Sold to: SaaS founders whose enterprise deal is "
    "stalled in procurement today. Price: $295 per questionnaire, up "
    "to 300 rows.\n"
    "The page: TrustSheet Desk / We fill vendor security questionnaires "
    "from your own policies, citing the exact source line for every "
    "answer. / For: seed to Series B SaaS founders…\n"
    "The Visitor, 74 out of 100: A worked row with a source line, good. "
    "But where is one whole questionnaire answered, from start to "
    "finish, with a flagged NEEDS HUMAN CONFIRMATION line too?\n"
    "The page now: TrustSheet Desk / We fill vendor security "
    "questionnaires from your own policies, citing the exact source "
    "line for every answer. / For: seed to Series B SaaS founders with "
    "an enterprise deal stalled in procurement. / $295 per "
    "questionnaire, up to 300 rows, 24-hour turnaround. / You give: "
    "the questionnaire…\n"
    "The Visitor, 91 out of 100, it stays: Four rows answered, one "
    "flagged NEEDS HUMAN CONFIRMATION, a source on each. That is the "
    "whole questionnaire I wanted to see. I stay."
)


def main() -> None:
    assert 1 <= len(EXCHANGE) <= 1000, len(EXCHANGE)
    assert EXCHANGE == EXCHANGE.strip()
    assert "$295 per questionnaire" in EXCHANGE
    assert "74 out of 100" in EXCHANGE
    assert "NEEDS HUMAN CONFIRMATION" in EXCHANGE
    assert "91 out of 100, it stays" in EXCHANGE
    # The flagged row is the point: it must appear in both the
    # Visitor's ask and the final verdict.
    assert EXCHANGE.count("NEEDS HUMAN CONFIRMATION") == 2
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCHANGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

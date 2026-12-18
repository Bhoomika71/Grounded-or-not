"""Command line interface for the grounding checker."""

import argparse
import json
from pathlib import Path

from grounded import check_answer


def main() -> None:
    parser = argparse.ArgumentParser(description="Check answer sentences against a reference text.")
    parser.add_argument("--reference", required=True, help="Path to the reference text file")
    parser.add_argument("--answer", required=True, help="Path to the answer text file")
    parser.add_argument("--threshold", type=float, default=0.75, help="Minimum content-word coverage (default: 0.75)")
    args = parser.parse_args()
    reference = Path(args.reference).read_text(encoding="utf-8")
    answer = Path(args.answer).read_text(encoding="utf-8")
    results = check_answer(reference, answer, args.threshold)
    print(json.dumps([result.to_dict() for result in results], indent=2))


if __name__ == "__main__":
    main()

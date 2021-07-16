"""Command-line entry point for PDF Merger Pro."""
from __future__ import annotations

import argparse
import logging
import sys

from .merger import PDFMerger
from .manifest import ManifestBuilder

logger = logging.getLogger(__name__)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a curated merge order for a stack of PDF fragments.",
    )

    parser.add_argument(
        "--source",
        required=True,
        help="Directory that contains the loose PDF fragments.",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Target file path for the merged PDF result.",
    )
    parser.add_argument(
        "--preview",
        action="store_true",
        help="Show the planned merge order without writing files.",
    )
    parser.add_argument(
        "--log",
        default="merge-plan.md",
        help="Path to the generated markdown log describing the merge.",
    )

    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    merger = PDFMerger(path=args.source)
    plan = merger.plan_order()

    manifest = ManifestBuilder(plan=plan, log_path=args.log)
    manifest.write()

    if args.preview:
        logger.info("Previewed %d fragments", len(plan))
        return 0

    merger.commit(plan=plan, target_path=args.output)
    logger.info("Merged %d fragments into %s", len(plan), args.output)
    return 0


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")
    sys.exit(main())

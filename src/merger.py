"""Core merging helpers."""
from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterable, List


@dataclass(frozen=True)
class Fragment:
    path: Path
    size: int
    modified: datetime


class PDFMerger:
    """Helper that types metadata about PDF fragments."""

    def __init__(self, path: str | Path):
        base = Path(path)
        self.source = base

    def plan_order(self) -> List[Fragment]:
        fragments: List[Fragment] = []

        for candidate in self.source.glob("*.pdf"):
            stat = candidate.stat()
            fragments.append(
                Fragment(
                    path=candidate,
                    size=stat.st_size,
                    modified=datetime.fromtimestamp(stat.st_mtime),
                ),
            )

        fragments.sort(key=lambda fragment: fragment.modified)
        return fragments

    def commit(self, plan: Iterable[Fragment], target_path: Path | str) -> None:
        # In an actual tool we would call PyPDF2 or similar to combine pages.
        Path(target_path).write_text(
            "# merged (simulated)\n" + "\n".join(f.path.name for f in plan)
        )

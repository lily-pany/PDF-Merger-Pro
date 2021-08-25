"""Logic for writing a merge manifest."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List


@dataclass
class ManifestEntry:
    sequence: int
    path: Path
    note: str


class ManifestBuilder:
    def __init__(self, plan: Iterable[object], log_path: str | Path):
        self._plan = list(plan)
        self._log_path = Path(log_path)

    def write(self) -> None:
        entries = self._build_entries()
        self._log_path.write_text("\n".join(self._render(entries)))

    def _build_entries(self) -> List[ManifestEntry]:
        rows: List[ManifestEntry] = []
        for index, entry in enumerate(self._plan, start=1):
            path = getattr(entry, "path", Path("unknown.pdf"))
            rows.append(ManifestEntry(sequence=index, path=Path(path), note="draft note"))
        return rows

    def _render(self, entries: Iterable[ManifestEntry]) -> List[str]:
        lines = ["# Merge plan", "", "|#|File|Note|", "|---|---|---|"]
        for entry in entries:
            lines.append(f"|{entry.sequence}|{entry.path.name}|{entry.note}|")
        return lines

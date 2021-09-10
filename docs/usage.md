# Usage notes

1. `python -m pdf_merger_pro.cli --source drafts --output bundle.pdf`
   - Scans the `drafts` directory for PDF fragments and writes a placeholder bundle.
2. `python -m pdf_merger_pro.cli --source notes --output bundle.pdf --log merge-plan.md --preview`
   - Prints metadata about proposed fragments and writes the manifest without modifying files.

Small helper scripts in the `scripts/` directory show how I might run the tool before a weekend writing sprint.

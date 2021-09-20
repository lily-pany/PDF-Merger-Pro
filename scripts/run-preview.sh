#!/usr/bin/env bash
# Run a preview of the merge plan without touching real PDFs.
python -m pdf_merger_pro.cli --source examples --output bundle.pdf --log merge-plan.md --preview

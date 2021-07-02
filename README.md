# PDF Merger Pro

PDF Merger Pro is a solo productivity tool that helps me stitch together scattered PDF notes and reports into a clean, shareable bundle.

## What it does

- scans a workspace for PDF fragments, sorts them by metadata, and proposes a merge order
- generates a lightweight manifest that highlights what each page/section is for
- includes a CLI-driven reviewer that lets me confirm the final table of contents before combining files
- leaves hooks to plug into next steps such as automated uploads or markdown exports

## Tech snapshot

- Python entry points for cross-platform access
- Templated YAML for describing merge policies
- Doctests and helper scripts to illustrate intended workflows

## Where it goes from here

1. Capture the early CLI help and scaffolding that mirrors how I normally build personal tools
2. Flesh out the helper modules that parse metadata and orchestrate merges
3. Add usage notes, sample configs, and sanity tests plus tidy metadata files

# Lab paper copy is a frozen snapshot — not canonical

The files under `lab/ba_peak_bias_growth/paper/` (`note.md`, `note.tex`, `note.pdf`) are a **frozen snapshot** hashed in `MANIFEST.sha256`. They must not be deleted or overwritten, so Engineer's reproduction manifest still verifies.

**Canonical paper sources** are the copies at the **bundle root**: `note.md`, `note.tex`, `note.pdf` (plus `number_check.md`, `references.bib`). The live working copies at `ba_peak_bias_growth/paper/note.*` currently match the bundle-root files byte-for-byte (same sha256 as the lab/ snapshot as of 23 November 2026). This marker exists so a later root-only edit cannot silently diverge, per `/workspace/lab/RULES.md` (bundled papers).

Do not build or quote the `lab/…/paper/` copy as the current note if it later differs from the root.

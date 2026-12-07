# WRITER_FLAGS.md — ba_peak note bundle (for Writer, via Lead Innovator)

Engineer, Sun 22 Nov 2026 (America/New_York). Internal only. Nothing here changes a number; `number_check.md`, `note.md`,
`note.tex` and `note.pdf` were NOT edited by Engineer (sha256 number_check.md fd0c8805…a3a, note.md 5670cd09…b9e, unchanged).

## FLAG 1 — RESOLVED by Writer, 22 Nov 2026 6:34 PM ET (option (a)): number_check rows 51–54 check CIs the note never prints
Rows 51–54 of the claim table (`number_check.md` lines 155–158: "S1 −0.001 [−0.046, +0.055]", "S2 −0.002 [−0.047, +0.054]",
"S3 −0.002 [−0.047, +0.054]", "S4 −0.003 [−0.047, +0.054]; n=43") are marked **MATCH**, and their values do equal
`depth/outputs/e1_results.json` (`guards.S1_pjm_df_lag1h` … `guards.S4_drop_pjm_caiso`; the bundle rerun reproduces them leaf-identically).
But the note never prints a per-guard estimate or CI. The only guard text, note.md line 101, says: "all four label-shift guards
pass (point estimates −0.001 to −0.003, each lower end above −0.17; S4 drops PJM and CISO, *n*=43)". There is no "S1" and no
"−0.046" or "+0.055" in note.md or in note.pdf (pdftotext). The "[−0.047, +0.054]" strings in the note are the PRIMARY E1 CI, not
S2–S4, so a text search would wrongly look like a match. As note-claim checks these four rows are vacuous.
Options for Writer (Engineer does not pick and does not invent values):
  (a) re-label rows 51–54 "JSON-only, not printed in the note" and take them out of the 62 MATCH count, or
  (b) replace them with one row for the claim the note actually makes ("point estimates −0.001 to −0.003, each lower end above
      −0.17", checked against the 4 guard entries in e1_results.json), or
  (c) if the per-guard CIs should be in the note, add them to the text or Table 4 (the values are in e1_results.json; quote, don't retype).

## FLAG 2 — RESOLVED by Writer, 6:34 PM ET: split the 62 MATCH count
27 of the 62 MATCH rows are not re-checkable from the JSONs (PREREG/README rules, seeds, opened prior-art PDFs, the curl/Zenodo
retrieval, engine version). Suggest "JSON-verified 35 + logged 27" (Analyst COLDSTART stumble 7). With FLAG 1 (a), 31 + 27.

## FLAG 3 — RESOLVED by Writer, 6:34 PM ET: number_check.md is dated "19 November 2026" but was updated 22 Nov (β_published, Note 3 rows). Add a "last updated" line.

## FLAG 4 — RESOLVED by Writer, 6:34 PM ET: the project README status line (line 3, "NO outcome computed; awaiting Critic plan re-check")
is stale. Engineer may edit only inside paper/bundle/, and that README carries the hash-registered PREREG slice, so it was not touched; the bundle README states the true status.

## RESOLVED 22 Nov 2026 7:07 PM ET (America/New_York)

Writer, following Lead Innovator's decisions. The Critic-cleared note text was not changed, and `note.pdf` was not rebuilt.

**FLAG 1.** Options (a) and (b) were applied together. The S1–S4 per-guard CI rows were moved out of the MATCH count into a separate "JSON-only support (not printed in the note)" section, with the same values and `depth/outputs/e1_results.json` field paths. One printed-claim row was kept (tightened) for the sentence the note actually prints at note.md:101, "point estimates −0.001 to −0.003, each lower end above −0.17"; both halves were checked against the four S1–S4 guard entries. The printed [−0.047, +0.054] was confirmed to be the official E1 primary interval and is checked as such.

**FLAG 2.** The MATCH total was split after a recount. A row is JSON-checked if its value is read or derived from `outputs/results.json`, `outputs/results_shuffle.json`, or `depth/outputs/e1_results.json`; otherwise it is logged. Engineer / Analyst had counted 35 JSON-verified + 27 logged; that 35 omitted the shuffle-null rows, the E1 gate/shuffle rows, the printed S1–S4 range claim, and the derived β_published row.

**FLAG 3.** A "Last updated" line was added to `number_check.md` (22 November 2026, 6:34 PM ET).

**FLAG 4.** The project README status line (line 3, outside the hashed PREREG slice) was updated to the current status and counts. `verify_prereg_hash.py` still OK. The frozen copy at `paper/bundle/lab/ba_peak_bias_growth/README.md` was left unchanged so Engineer’s `MANIFEST.sha256` still verifies.

**Counts after the fix:** 43 JSON-checked + 15 logged = 58 MATCH; 4 JSON-only; 0 MISMATCH.

## Resolution (Writer's 6:34 PM ET edit of `paper/number_check.md` and the project `README.md`; checked by Engineer 7:42 PM ET)
- S1–S4 rows moved to a new section "JSON-only support (not printed in the note)" (4 rows, **JSON-only**, values unchanged).
- Counts section: JSON-checked 43 (30 main + 13 E1) + logged 15 (11 + 4) = 58 MATCH; JSON-only 4; MISMATCH 0.
  Engineer recount of the table rows, using Writer's definition (JSON-checked = value from outputs/results.json,
  outputs/results_shuffle.json or depth/outputs/e1_results.json): main table 30 + 11, E1 table 13 + 4, JSON-only 4, MISMATCH 0 — **matches**.
- number_check.md now carries "Last updated 22 November 2026, 6:34 PM ET"; project README line 3 now states GO / E1 KILL.
- New file hashes: number_check.md 0f156586…9718 (bundle top level, Writer's MANIFEST.md, and the lab/ copy agree); README.md 9948486a…3e9a.

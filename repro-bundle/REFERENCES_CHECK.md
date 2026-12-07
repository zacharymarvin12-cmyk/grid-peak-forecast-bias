# REFERENCES_CHECK.md — ba_peak_bias_growth note

Internal packaging check. Every bibliography URL or DOI in `references.bib` was re-opened on **22 November 2026, 11:09–11:10 AM ET (America/New_York)** with `curl -sIL` (User-Agent: lab-reference-check/1.0, 30 s timeout). The Zenodo record API for Note 3 was also fetched the same morning (`curl -sL` / `curl -sIL`, HTTP 200).

| Key | URL or DOI opened this check | HTTP status chain (`curl -sIL`) | Final | Status | Notes |
|---|---|---|---|---|---|
| guerra2026dayahead | https://doi.org/10.5281/zenodo.22883589 | 302, 302, 200 | 200 | opened | Landed at https://zenodo.org/records/22883589. |
| cardinal2026note3 | https://doi.org/10.5281/zenodo.23327590 | 302, 302, 200 | 200 | opened | Landed at https://zenodo.org/records/23327590. The record API https://zenodo.org/api/records/23327590 returned HTTP 200, `access_right` open, licence CC BY 4.0, one free file: `cardinal-grid-note-03-open-forecaster-43-bas.pdf` (164,188 bytes, md5 `3b59fa9acb69dc0f67a812cec8a609e5`). Downloaded 22 November 2026, 11:10 AM ET, without payment or sign-up, to `bundle/sources/`. sha256 `feace1264e215d43af949471b45ee3dd07a2c5503ef91c3a74132fa15e161d33` matches the downloaded file. |

**Summary.** 2 bib entries. Both opened this check (final HTTP 200). **No blocked entries.** Note 3 source was retrieved as a free open-access PDF.

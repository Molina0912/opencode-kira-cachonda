---
name: research-autonomous
description: Continuous knowledge-base refresh. The skill orchestrates `research-scout` to fetch, deduplicate, and rank evidence for any open question; results are stored as EvidencePacks. Use to keep agents aware of new OSS frameworks, CVEs, or papers without manual intervention.
triggers:
  - "research the latest"
  - "audit oss"
  - "look up"
---

# research-autonomous

## What it does

- Issues batched, parallel web fetches via the `research-scout` specialist.
- Deduplicates URLs and quotes.
- Scores findings (peer-reviewed > official docs > blogs > forums).
- Persists `EvidencePack` JSON for downstream agents.

## Typical workflows

| trigger                     | output                                                            |
| --------------------------- | ----------------------------------------------------------------- |
| "audit oss alternatives"    | EvidencePack with top-5 projects, license, stars, last release    |
| "scan recent CVEs"          | EvidencePack with CVE IDs, severity, affected packages, fixes     |
| "compare frameworks X vs Y" | EvidencePack with feature-matrix, benchmark URLs                  |

## Anti-hallucination rules

- Never cite a URL not fetched in-session.
- Every claim ≥ 2 independent sources or `confidence ≤ 0.5`.
- Mark unreachable URLs explicitly (`status: "unreachable"`).

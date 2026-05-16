---
name: code-refactor
description: Semantics-preserving transformations across an entire codebase: rename, extract function/class, split large files, move modules. Always paired with the regression validator. Use for cleanup passes or after a large feature lands.
triggers:
  - "refactor"
  - "split"
  - "rename"
  - "extract"
---

# code-refactor

## Safe transformations

- Rename symbol (update all refs via LSP / ast-grep)
- Extract function / class
- Inline helper used only once
- Split files > 150 lines
- Move file (update imports)

## Forbidden in a single run

- Changing public type signatures (delegate back to orchestrator)
- Adding/removing dependencies
- Behavior changes (even tiny)

## Invariants enforced

1. Tests pass **before and after** with identical results.
2. Public API hash (`runtime/contracts/api.lock.json`) unchanged.
3. Diff is reviewable: ≤ 300 lines per commit.

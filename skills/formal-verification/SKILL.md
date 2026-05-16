---
name: formal-verification
description: Generate invariants, pre/postconditions, and property-based tests for critical modules. Wraps Hypothesis (Python) and fast-check (TS). Use for parsers, schedulers, financial logic, or any module where edge-case bugs are unacceptable.
triggers:
  - "verify correctness"
  - "property test"
  - "invariants"
---

# formal-verification

## Output

For each target function:

1. List of invariants (NL + machine-readable).
2. Property tests (Hypothesis / fast-check).
3. Run log proving the properties hold.

## Workflow

```
target_function ──► invariant_extractor ──► property_test_generator
                                          │
                                          ▼
                                    run + diagnose
                                          │
                          ┌───────────────┴──────────────┐
                          ▼                              ▼
                  all properties PASS              counterexample
                          │                              │
                          ▼                              ▼
                    return report                  return witness
                                                   (no auto-fix)
```

## Contracts utility

`runtime.utils.contracts` ships small `require`/`ensure` decorators when
external libs are not available:

```python
from runtime.utils.contracts import require, ensure

@require(lambda x: x >= 0, "x must be non-negative")
@ensure(lambda r: r >= 0)
def sqrt(x: float) -> float:
    return x ** 0.5
```

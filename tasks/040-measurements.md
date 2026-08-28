# Task 040 — Measurement provenance and numeric editing domain

## Goal
Represent measured/estimated/derived physical values without losing provenance.

## Read
- `docs/product-specs/product.md`
- `docs/design-docs/domain-model.md`
- `docs/design-docs/interaction-contracts.md`

## Scope
- Implement Measurement creation/update helpers.
- Parse common metric inputs into millimeters (e.g. `352`, `352cm`, `3.52m`, `3520mm`) with a clearly documented default input unit for Japanese UI.
- Preserve confirmed/measured state.
- Provide formatting helpers for cm/mm display without changing stored value.
- Add tests for parsing, invalid input and provenance persistence.

## Non-goals
- No global constraint solving.
- No visual measurement editor yet.

## Acceptance criteria
- Equivalent metric inputs normalize to the same mm value.
- Invalid/ambiguous input produces a user-handleable error result.
- Confirmed measurement is never downgraded or overwritten by a derived helper without explicit caller intent.

## Verification
Run domain/geometry tests.

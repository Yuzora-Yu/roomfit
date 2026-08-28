# Task 130 — Layout variants

## Goal
Let users compare multiple furniture arrangements without duplicating room geometry or furniture definitions.

## Read
- `docs/design-docs/domain-model.md`
- `docs/product-specs/product.md`

## Scope
- Create/rename/switch layout variants.
- Duplicate current variant by copying Placements only.
- Keep shared floor geometry/furniture inventory unchanged.
- Persist variants locally.

## Non-goals
- No side-by-side comparison metrics yet.

## Acceptance criteria
- Duplicating a variant does not duplicate Furniture or Wall entities.
- Moving furniture in variant B does not move its Placement in variant A.
- Switching/reloading preserves each variant.

## Verification
Run domain tests and Playwright variant duplication/switch flow.

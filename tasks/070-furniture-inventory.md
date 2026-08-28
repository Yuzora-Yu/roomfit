# Task 070 — Furniture inventory

## Goal
Allow users to create and manage reusable furniture independent of any room placement.

## Read
- `docs/product-specs/product.md`
- `docs/design-docs/domain-model.md`
- `docs/design-docs/ux-ui.md`

## Scope
- Inventory list/panel.
- Create furniture form with name, width, depth and optional height.
- Furniture status/category plumbing kept lightweight.
- Select/view furniture details and notes field if trivial.
- Domain tests for inventory identity.

## Non-goals
- No URL extraction, photos or cloud sync.
- No placement on canvas yet.

## Acceptance criteria
- User can create `ソファ 198x92cm` and see it in inventory.
- Stored dimensions equal 1980x920mm.
- Furniture exists with no Placement.
- Form does not require advanced metadata.

## Verification
Run domain tests and Playwright create-inventory-item flow.

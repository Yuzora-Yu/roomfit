# Task 160 — Mobile measurement mode

## Goal
Make on-site measurement efficient on a phone without shrinking the desktop editor.

## Read
- `docs/design-docs/ux-ui.md`
- `docs/product-specs/product.md`

## Scope
- Responsive mobile canvas shell with bottom sheet controls.
- Guided list of remaining measurements.
- Selecting a measurement highlights its wall/opening.
- Fast numeric entry and next-item progression.
- Preserve all desktop/domain measurement semantics.

## Non-goals
- No LiDAR or Bluetooth devices.
- No full mobile parity with advanced desktop editing.

## Acceptance criteria
- User can identify next unmeasured wall, enter value, and advance with one-handed-friendly controls.
- Target location is visually highlighted.
- Touch targets and keyboard/input behavior are usable on common mobile viewport sizes.

## Verification
Run responsive Playwright tests with at least one mobile viewport.

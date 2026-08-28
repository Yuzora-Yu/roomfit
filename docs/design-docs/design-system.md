# Design system direction

This is intentionally small. Codex may evolve it as real screens appear, but must preserve the interaction philosophy.

## Visual character

- Calm, precise, residential rather than engineering-heavy.
- Strong canvas focus.
- Neutral surfaces, restrained accents.
- Measurements are readable but not visually dominant until selected/relevant.
- Avoid excessive cards, gradients and decorative chrome.

## Density

Desktop can be information-dense around inspectors, but canvas should remain spacious. Mobile uses bottom sheets and progressive disclosure.

## Typography

Use a modern system/UI sans-serif stack unless branding later specifies otherwise. Numeric measurements should use tabular numerals where available.

## Core component families

- AppHeader
- LeftToolPanel / InventoryPanel
- InspectorPanel
- BottomSheet
- SegmentedViewSwitch (2D / Split / 3D)
- MeasurementLabel
- StatusBadge
- InlineDimensionEditor
- FurnitureCard
- ContextToolbar
- Toast/InlineWarning
- SaveStatus

## Status semantics

Measurement status always combines shape/icon/text with color:
- unknown: `?`
- estimated: `≈`
- derived: `○`
- measured: `✓`
- conflict: `!`

## Motion

Use motion to communicate spatial action, not decorate. Snap hints and 3D updates may animate subtly; measurements should not bounce or distract.

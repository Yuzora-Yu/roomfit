# UX/UI specification

## Design thesis

The product should feel like measuring and arranging a home, not operating CAD software.

## Desktop information architecture

```text
Header: project + view mode + undo/redo + save state
Left: things to add (room/building elements/furniture/inventory)
Center: spatial canvas
Right: properties/actions for the selected object
Bottom/subtle: zoom, grid, snap
```

Do not duplicate selected-object properties into the global toolbar.

## Main modes

- 2D — primary editing mode.
- Split — 2D + derived 3D.
- 3D — comprehension/inspection; precision editing is secondary.

## Progressive disclosure

When nothing is selected, keep controls sparse.

Wall selection reveals:
- length/state
- thickness if advanced
- add door/window

Furniture selection reveals:
- dimensions
- 90° rotate
- note/details
- nearest clearances
- return to inventory

Room selection reveals:
- name
- ceiling height
- area

## Measurement UI

Prefer in-context editing near the wall over forcing attention into the inspector.

Example Japanese states:

- `?` 未測定
- `約 352cm` 推定
- `352cm ✓` 実測
- `352cm ○` 自動算出
- `352cm !` 矛盾

Use icon/text as well as color.

## Conflict language

Bad: `Invalid geometry constraint.`

Good: `寸法が30mm合っていません。左側か右側の壁をもう一度測ると解決できそうです。`

Do not blame the user and do not silently “fix” data.

## Furniture registration

First-time form should be minimal:

- 名前
- 横幅
- 奥行き
- 高さ（任意）

Primary CTA: `登録して置く`

Advanced metadata belongs in details after creation.

## Drag behavior

On pointer down, select. After a small movement threshold, begin drag. During drag:

- show real-scale footprint/ghost,
- apply visible snap hints,
- compute lightweight collision feedback,
- update nearby clearances when inexpensive.

On pointer up, commit one undoable placement command.

## Rotation

`↻ 90°` is a first-class button. Free rotation is secondary. Snap to 0/90/180/270 degrees by default.

Do not show resize handles on furniture.

## Clearance display

Only show useful distances around the selected furniture by default. Avoid dimension clutter across the entire plan.

Potential representation:

```text
        ↑ 840mm
←460mm [ SOFA ] 720mm→
        ↓ 630mm
```

## Warnings

Warnings should explain consequence, not just state invalidity.

Example: `置くことはできますが、ドアの開閉範囲と重なっています。`

Most warnings do not block placement.

## Mobile

Do not squeeze the desktop three-column layout. Use full canvas plus bottom navigation/sheets. Measurement mode should become a guided checklist highlighting the next location to measure.

## Empty state

Primary message:

`まず部屋の形をざっくり描いてください。寸法はあとから入力できます。`

## Accessibility

- Visible focus states.
- Touch targets approximately 44px or larger.
- Color is never the sole carrier of state.
- Keyboard alternatives for core desktop actions.
- Canvas objects need accessible names where practical.

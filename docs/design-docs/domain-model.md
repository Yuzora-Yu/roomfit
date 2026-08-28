# Domain model

All physical linear values use integer millimeters unless a documented exception is necessary.

## Core entities

```ts
export type Millimeters = number;
export type Radians = number;

export interface Vertex {
  id: string;
  xMm: Millimeters;
  yMm: Millimeters;
}

export interface Wall {
  id: string;
  floorId: string;
  startVertexId: string;
  endVertexId: string;
  thicknessMm: Millimeters;
  heightMm: Millimeters;
}

export type MeasurementSource =
  | 'manual_measured'
  | 'manual_estimated'
  | 'system_derived'
  | 'imported'
  | 'device';

export interface Measurement {
  id: string;
  targetType: 'wall' | 'opening' | 'room' | 'furniture';
  targetId: string;
  dimensionType: string;
  valueMm: Millimeters;
  source: MeasurementSource;
  confirmed: boolean;
}

export interface Furniture {
  id: string;
  name: string;
  widthMm: Millimeters;
  depthMm: Millimeters;
  heightMm?: Millimeters;
  category?: string;
  status: 'owned' | 'candidate' | 'stored' | 'sell' | 'archived';
  notes?: string;
}

export interface Placement {
  id: string;
  layoutVariantId: string;
  furnitureId: string;
  roomId?: string;
  xMm: Millimeters;
  yMm: Millimeters;
  zMm: Millimeters;
  rotationRad: Radians;
  locked?: boolean;
}
```

These interfaces are illustrative. Exact serialization should be versioned and tested.

## Important separation

`Furniture` answers: **what physical item is this?**

`Placement` answers: **where is that item in this layout?**

Deleting a Placement must not delete Furniture.

## Layout variants

A LayoutVariant shares the same room geometry and references independent placement sets.

```ts
interface LayoutVariant {
  id: string;
  floorId: string;
  name: string;
  createdFromVariantId?: string;
}
```

## Openings

```ts
interface Opening {
  id: string;
  wallId: string;
  kind: 'door' | 'window' | 'opening';
  offsetFromStartMm: Millimeters;
  widthMm: Millimeters;
  heightMm: Millimeters;
  sillHeightMm?: Millimeters;
  hingeSide?: 'left' | 'right';
  swing?: 'in' | 'out';
}
```

Keep semantic door swing data separate from rendered arc geometry.

## Derived data

Room polygons, furniture world polygons, collision sets, clearances and 3D meshes should be derivable where practical. Cache only if profiling requires it, and invalidate deterministically.

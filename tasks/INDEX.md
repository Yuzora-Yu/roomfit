# Task index

| ID | Task | Depends on |
|---:|---|---|
| 000 | Bootstrap workspace | — |
| 010 | Domain foundation | 000 |
| 020 | Geometry wall primitives | 010 |
| 030 | Simple room detection | 020 |
| 040 | Measurement provenance | 010, 020 |
| 050 | 2D editor shell | 000, 010 |
| 060 | Wall drawing/editing | 020, 030, 040, 050 |
| 070 | Furniture inventory | 010, 050 |
| 080 | Placement/drag/rotate | 020, 050, 070 |
| 090 | Distance/collision | 020, 030, 080 |
| 100 | Local persistence | 060, 080 |
| 110 | Undo/redo | 060, 080, 100 |
| 120 | Doors/windows | 020, 060, 100 |
| 130 | Layout variants | 070, 080, 100 |
| 140 | Derived 3D | 060, 080, 100 |
| 150 | Measurement conflicts | 040, 060, 110 |
| 160 | Mobile measurement mode | 040, 060, 100 |

Dependencies are sequencing guidance, not an excuse to implement future tasks early.

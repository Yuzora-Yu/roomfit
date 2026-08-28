# Persistence specification

## MVP model

Use local-first IndexedDB. A page reload must restore projects, geometry, furniture, placements and layout state.

A wrapper such as Dexie is acceptable. Persistence code must not leak IndexedDB details into geometry functions.

## Suggested stores

- projects
- floors
- walls/vertices or normalized floor snapshot
- measurements
- furniture
- layoutVariants
- placements
- operation/history metadata where useful

A pragmatic MVP may store versioned project snapshots if migration/versioning is explicit. Do not store one opaque unversioned blob with no migration path.

## Schema versioning

Every persisted project representation must have a schema version. Migrations must be deterministic and covered by tests once more than one version exists.

## Auto-save

- Commit domain state first in memory.
- Persist soon after the mutation.
- Coalesce high-frequency preview updates; persist the final committed drag, not every pointermove.
- Persistence failure must surface a recoverable status.

## Undo/redo

Undo history is session/domain behavior, not a replacement for persistence. Prefer command/event records for meaningful mutations, with enough information to invert them deterministically.

## Future cloud sync

When introduced, local storage remains the fast local source. Remote sync should use operations or versioned snapshots with conflict handling. Do not redesign the MVP around a server prematurely.

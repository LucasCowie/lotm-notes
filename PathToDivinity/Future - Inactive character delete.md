# Future update: delete inactive characters

Status: planned, not built (noted 2026-10-21).

The inactivity system on `neoforge-1.21.1` only **demotes** an inactive Sequence 0 player to Sequence 1 (and frees their Seq 0 slot). Deleting the character itself was left for a later update.

## What the later update should do
- Inactive players past the timeout get their character deleted, not just demoted.
- Decide then: does "delete" wipe only beyonder data (pathway, sequence, abilities), or inventory/XP too?
- Also clear their saved profile snapshots in `PlayerProfileData`, so they can't switch back to the old character.
- Reuse the existing inactivity tracking (`InactivityData`, the `[inactivity]` config section); only the action at the timeout changes.

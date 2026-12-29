# Working on IKHIS

The atlas is a navigable diagram of human immune relationships. The dictionary
defines its concepts. The studies explain what people actually measured. Start
with the current request, [the blueprint](research/BLUEPRINT.md) and
[the atlas guide](immune-atlas/README.md). The historical pilots have their
own scope and decisions.

## Atlas steward

The permanent brief for **Atlas Steward** is
[`atlas_steward`](.codex/agents/atlas_steward.toml).

- For every assignment, resumption or recheck as the atlas steward, read that
  file in full before reviewing anything. Apply its `developer_instructions`.
  This also applies to a reviewer called “atlas steward” in a client without
  named roles. A conversation summary cannot replace the file.
- When assigning the role, use the named project agent if available. Otherwise
  give the reviewer the path above and the same read-only remit. Supply the current
  goal, changes to review and any outstanding objections. Keep authorship and
  review separate. If the brief cannot be read, flag the missing review.
- For substantive atlas iterations, use the steward for an early scope check and
  a recheck of the actual changes before handoff. Reuse the reviewer's context when
  possible. The author fixes findings, rebuilds the outputs and records unresolved
  limitations. Routine unrelated work needs no atlas review.
- The role is read-only. A child may inherit the parent session's permissions.
  For a separately sandboxed review, the following command starts a dedicated
  read-only Codex session from the repository root.

```sh
codex --ask-for-approval never exec --sandbox read-only --ephemeral \
  'Act as atlas_steward. Read .codex/agents/atlas_steward.toml in full and follow its developer_instructions. Review the current atlas changes.'
```

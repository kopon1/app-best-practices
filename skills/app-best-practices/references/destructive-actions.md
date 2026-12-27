# Destructive & irreversible actions

## Pick the right friction

Match the guard to the cost of being wrong. Over-confirming trains users to click
through; under-confirming loses data.

| Cost of mistake | Guard |
|---|---|
| Trivial, instantly reversible (toggle, reorder, mark read) | Nothing |
| Small, reversible (remove an item from a list) | **Undo toast**, no dialog |
| Real but recoverable (delete a doc, soft-deleted 30 days) | Undo toast + it's in Trash |
| Loses work permanently (hard delete, discard draft) | Confirm dialog |
| Cascades or affects others (delete project + all tasks, remove a member) | Confirm dialog naming the cascade |
| Catastrophic / irreversible (delete account, delete workspace, revoke all keys) | **Type-to-confirm** the resource name |

**Prefer undo over confirm** whenever the operation can be reversed. A dialog
interrupts every correct action to prevent a rare wrong one; undo does the
opposite. Undo requires a real soft-delete or a delayed commit — implement it,
don't fake it with a client-side timer that loses on refresh.

## Confirm dialogs

- [ ] Title states the action and the object: "Delete `Q3 Roadmap`?"
- [ ] Body states the consequence, specifically and countably: "This permanently
      deletes the project and its 14 tasks. This can't be undone."
- [ ] Confirm button says the verb — **"Delete project"**, never "OK" / "Yes".
- [ ] Confirm button is styled destructive (red/danger).
- [ ] Cancel is the default focus. Escape and backdrop click cancel.
- [ ] Never make the destructive button the default-focused/Enter action.
- [ ] Confirm button shows a busy state and disables on click; the dialog stays
      open until the operation resolves so failures land somewhere visible.
- [ ] Failure keeps the dialog open with an inline error, or closes with an error
      toast — but the item must reappear in the list if it wasn't deleted.
- [ ] No nested dialogs. One confirm, then act.

## Type-to-confirm

For account/workspace deletion, key revocation, production data wipes:

- [ ] User types the exact resource name (or "DELETE"). Case-sensitive, trimmed.
- [ ] The string to type is shown and selectable but ideally not
      copy-paste-trivial (showing it is fine; auto-filling it is not).
- [ ] List everything that will be destroyed above the input, with counts.
- [ ] Mention billing/seat/export implications if any.
- [ ] Offer **export before delete** for anything the user authored.
- [ ] Confirm stays disabled until the text matches exactly.

## Undo

This section is the **one-shot undo toast** after a single destructive action.
A full history stack — `Cmd+Z`/`Cmd+Shift+Z`, coalescing, redo invalidation,
per-user undo in collaborative editors — is a different problem:
see `undo-redo.md`.

- [ ] Undo affordance appears immediately in the same visual region as the action
      or in the toast.
- [ ] Window of 5–10s minimum; longer (or persistent Trash) for high-value data.
- [ ] Undo actually restores position/order/state, not just existence.
- [ ] Undoing is itself confirmed ("Restored").
- [ ] If the user navigates away, either the undo survives or the delete has
      already committed — never a dangling promise.
- [ ] Keyboard `Cmd/Ctrl+Z` where an undo stack exists in-app.

## Other destructive-adjacent actions

These get forgotten because they don't say "delete":

- Discarding an unsaved draft / closing a composer with content
- Navigating away from a dirty form
- Overwriting on import ("Replace existing" mode)
- Regenerating an API key (invalidates the old one — say so)
- Removing a collaborator (they lose access *now*; say what happens to their work)
- Leaving a workspace as the only admin (block it, explain, offer transfer)
- Changing a plan downward (what data/seats get dropped?)
- Disconnecting an integration (what stops working?)
- Bulk-editing a filtered selection ("this applies to all 1,240 matching rows")
- Cancelling a long job midway (is partial work kept or rolled back? say which)

## Server-side rules

- [ ] Authorize the delete server-side. A hidden button is not a permission check.
- [ ] Cascade behavior is explicit and matches what the dialog promised.
- [ ] Soft-delete has an actual purge policy, and it's documented.
- [ ] Deletes are logged/auditable for shared resources — "who deleted the
      client's file" is a question that gets asked.

## Quick check

Three things to try before calling it done:

1. Click Delete by accident. How many steps does it take to get everything back?
2. Read the confirm dialog without looking at the page behind it. Does it name
   what will be lost?
3. Call the delete endpoint directly as a user without permission. Is it refused?

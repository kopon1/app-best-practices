# CRUD

## Create

- [ ] Trigger is discoverable — a primary button in a predictable spot, plus a
      CTA inside the empty state.
- [ ] Focus lands on the first meaningful field when the form/modal opens.
- [ ] Submit is **disabled while in flight** and shows a busy state. Double-submit
      must be impossible (guard the handler too, not just the button).
- [ ] Idempotency on the server for retryable creates, or a client-side request
      key. A retried POST must not create two records.
- [ ] Sensible defaults pre-filled; don't make users type what you can infer
      (owner = current user, date = today, workspace = current).
- [ ] On success: the new item is **visible** — appended to the list, scrolled to,
      briefly highlighted, or navigated to. "It worked, now go find it" is a fail.
- [ ] "Create another" option when bulk entry is plausible.
- [ ] Cancel/close asks to confirm if anything was typed (see `forms.md`).
- [ ] Server-side validation errors map back to the specific field, not a generic
      toast.
- [ ] Names/slugs: check uniqueness before submit if you can, and say what's
      taken.

## Read

- [ ] Loading state for the initial fetch (skeleton preferred over spinner for
      known layouts).
- [ ] Empty state with a reason and an action.
- [ ] Error state with a **Retry** button.
- [ ] Not-found (deleted or bad ID) is distinct from error — say "This project
      doesn't exist or was deleted" and offer a way back.
- [ ] No-permission is distinct from not-found — decide deliberately which you
      leak (see `auth-and-permissions.md`).
- [ ] Deep-linkable: the detail view has its own URL.
- [ ] Stale data refreshes on window focus / after mutations elsewhere.

## Update

- [ ] Edit affordance is obvious (pencil, click-to-edit with hover cue, or an
      Edit button). Inline editing must *look* editable before you click.
- [ ] Current values pre-filled — never make the user retype what exists.
- [ ] Dirty tracking: Save is disabled until something changed.
- [ ] Optimistic update where the operation is fast and reversible; roll back
      visibly on failure with an error, not a silent revert.
- [ ] Concurrent edit handling: if the record changed since you loaded it, don't
      blindly overwrite. At minimum detect and warn; ideally show what changed.
- [ ] Unsaved-changes guard on close/navigate.
- [ ] Autosave, if used, shows status ("Saving…" / "Saved 2s ago") and handles
      failure by keeping the local value and retrying.
- [ ] Renaming updates every visible reference (breadcrumb, tab title, list row).

## Delete / archive

Full treatment in `destructive-actions.md`. Minimum:

- [ ] Confirmation *or* undo — never neither.
- [ ] Say what will be deleted, by name, and what it cascades to ("and its 14
      tasks").
- [ ] Removed from the list immediately; don't require a refresh.
- [ ] Deleting the item you're currently viewing navigates somewhere sensible.
- [ ] Prefer soft-delete/archive for anything a user authored.

## Bulk actions

- [ ] Selection is visible and counted ("3 selected").
- [ ] Select-all clarifies scope: this page vs. all matching results.
- [ ] Clear selection is one click, and selection clears on filter change (or
      says it didn't).
- [ ] Bulk destructive actions always confirm, with the count in the copy.
- [ ] Partial failure is reported per-item: "Deleted 8 of 10. 2 failed: …" with a
      retry for the failures. Never report "Done" when it half-worked.
- [ ] Progress for long bulk jobs; cancellable if it runs >5s.

## Duplicate / archive / restore

- [ ] Duplicate names the copy predictably ("Project (copy)") and opens it for
      rename.
- [ ] Archive is reversible and archived items are findable (a filter or an
      Archived view) — otherwise it's just a slower delete.
- [ ] Restore puts it back where it was, or says where it went.

## Ordering and identity

- [ ] New items appear in the order the user expects (usually top for
      newest-first lists).
- [ ] Stable keys — never index-based keys on a reorderable/filterable list.
- [ ] Optimistic items get a temporary ID that's reconciled, and can't be
      double-acted-on before the server responds.

## Quick check

Three things to try before calling it done:

1. Create something, then reload. Is it there, once, and easy to find?
2. Open the same record in two tabs, change both and save both. Does the second
   save warn before overwriting?
3. Delete the last item on a page. Does the list land somewhere sensible?

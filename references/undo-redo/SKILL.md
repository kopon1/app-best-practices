# Undo / redo

Two different things share the word "undo." Don't confuse them:

- **Undo toast** — a one-shot escape hatch after a single destructive action.
  Covered in `../destructive-actions/SKILL.md`. Most apps need only this.
- **Undo/redo stack** — a persistent history the user can walk backward and
  forward through with `Cmd+Z` / `Cmd+Shift+Z`. This file.

## Do you need a stack?

Build one when the user makes **many small, sequential, reversible edits to a
document they own**: text/rich-text editors, canvas and design tools, diagram
and node editors, spreadsheets, form builders, kanban boards with drag-reorder,
image editors, query builders.

Don't build one for: navigation, CRUD-list apps where each action is a discrete
server mutation (use undo toasts), settings toggles, or anything where the user
thinks in terms of "records" rather than "a document."

Half-implementing this is worse than not having it. A `Cmd+Z` that undoes some
actions but silently ignores others teaches users they can't trust it, and then
they lose work. **If you ship the shortcut, every mutating action in that surface
must participate.**

## Architecture

- [ ] Model edits as **commands** with `apply` / `invert` (or snapshots for small
      state). Don't try to reverse-engineer undo from diffing after the fact.
- [ ] Prefer inverse-operations over full snapshots for large documents;
      snapshots are fine and much simpler for small state.
- [ ] Two stacks: `undo` and `redo`. Undo pops from one, pushes to the other.
- [ ] **A new edit clears the redo stack.** Non-negotiable — a redo that replays
      onto diverged state corrupts the document.
- [ ] Cap the history depth (50–100 typical) and evict oldest. Unbounded history
      is a memory leak in long sessions.
- [ ] Every mutation path goes through the command layer. An edit that bypasses
      it is invisible to undo, and that's the bug users report as "undo is
      broken."
- [ ] Serializable commands if history needs to survive a refresh or sync.

## Granularity and coalescing

The most common complaint about undo is that it's too fine-grained — one
`Cmd+Z` per character is useless.

- [ ] **Coalesce** consecutive same-type edits into one entry: continuous typing,
      a drag (one entry for the whole drag, not per mouse-move), a slider drag,
      rapid increments.
- [ ] Break the coalescing group on: a pause (~500ms–1s), a caret move, a
      different edit type, a blur, or an explicit save.
- [ ] One user-perceived action = one undo entry, even when it's many internal
      mutations. Pasting 40 rows is one undo. Deleting a group of 12 shapes is
      one undo.
- [ ] Compound/transaction API so a multi-step operation registers atomically.
- [ ] Don't record no-ops — a "change" that changed nothing must not consume an
      undo slot.

## Restoring context, not just data

Undo that restores the data but not the user's place feels broken.

- [ ] Restore **selection** — the reverted shapes/rows/text are re-selected.
- [ ] Restore **caret/cursor position** in text.
- [ ] Restore **scroll position**, scrolling the affected region into view if
      it's off-screen. Undoing something the user can't see is disorienting —
      scroll to it and briefly highlight it.
- [ ] Restore expanded/collapsed and active-panel state where it's part of the
      edit.
- [ ] Move focus sensibly — don't leave focus on a deleted element.
- [ ] Undoing an action on a different page/tab/artboard navigates there first.

## Keyboard and UI

- [ ] `Cmd/Ctrl+Z` undo. `Cmd+Shift+Z` **and** `Ctrl+Y` redo (Mac and Windows
      conventions differ; support both).
- [ ] Shortcuts don't fire while typing in an unrelated input — and native
      `Cmd+Z` inside a plain text field must keep working, not get swallowed by
      the document-level handler.
- [ ] Visible Undo/Redo buttons for discoverability, disabled when the stack is
      empty (disabled, not hidden — their presence tells users history exists).
- [ ] Label what will happen: "Undo delete shape" in the menu/tooltip, not just
      "Undo". This is cheap and disproportionately reassuring.
- [ ] Announce the result to screen readers via a live region ("Undid: delete 3
      rows").
- [ ] Consider a history panel for complex tools — a list of steps, click to jump.
      If you offer jump-to-step, the intermediate entries must be re-appliable.
- [ ] Holding the shortcut repeats smoothly without dropping entries.

## Persistence and sync

- [ ] Decide and document whether history survives a page refresh. Most apps:
      no — and that's fine, but then autosave must be solid so refresh doesn't
      lose the *content*.
- [ ] If edits are synced to a server, undo must produce a **new forward
      operation**, not a rollback of the stored state — otherwise concurrent
      clients diverge.
- [ ] Optimistic undo follows the same rules as any optimistic update: revert
      visibly and tell the user if the server rejects it.
- [ ] Offline edits and their undo entries reconcile on reconnect without
      duplicating.

## Collaborative editing

- [ ] Undo is **per-user, not global**. `Cmd+Z` must undo *my* last edit, never a
      collaborator's — this is the single biggest trust failure in multiplayer
      editors.
- [ ] A remote edit arriving must not invalidate my local redo stack unless it
      genuinely conflicts.
- [ ] Undoing an edit to something another user has since changed or deleted:
      define the behavior (skip it, or apply what still applies) and never crash
      or silently corrupt.
- [ ] Presence/awareness makes the outcome explainable — show whose change moved.

## Actions that can't be undone

- [ ] Keep a documented list: sending, publishing, payments, external API calls,
      irreversible destructive operations.
- [ ] Non-undoable actions **do not silently do nothing** on `Cmd+Z`. Either they
      don't enter the stack and the previous entry undoes normally, or you tell
      the user "This can't be undone." Deciding which per action is required.
- [ ] Better: gate those actions with a confirm up front (see
      `../destructive-actions/SKILL.md`) rather than relying on undo.
- [ ] A mixed compound action (some parts reversible, some not) should be split
      or blocked, never partially undone.

## Verify before shipping

1. Make 10 varied edits, undo all 10, redo all 10. Document identical? Selection
   sane at each step?
2. Undo 5, make a new edit — redo must be gone and unreachable.
3. Type a sentence — does it undo in words/chunks or one letter at a time?
4. Drag something across the canvas — one undo entry or fifty?
5. Undo something scrolled off-screen — does the view go to it?
6. Undo in a text input inside your app — does the native field undo still work?

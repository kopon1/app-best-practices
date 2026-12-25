# Examples

## Members table

The same small feature, a list of members you can search and remove, built twice:

- [`without.html`](members-table/without.html) covers the happy path only.
- [`with.html`](members-table/with.html) follows the checklists.

Clone the repo and open either file in a browser. There is nothing to install.
Both use the same pretend server, so you can compare how they behave:

| Try this | Without | With | Checklist |
|---|---|---|---|
| Open the page | Blank until the data arrives | Placeholder rows | `feedback` |
| Add `?fail=1` to the address | A blank table, forever | Says what happened, with **Try again** | `states` |
| Add `?empty=1` | A blank table | "No members yet" | `states` |
| Search for `zzz` | A blank table | Says nothing matched, with **Clear search** | `states` |
| Refresh after searching | The search is lost | The search is still there | `navigation-and-state` |
| Remove someone | Gone, with no way back | Gone, with **Undo** | `destructive-actions` |
| Remove someone with `?fail=1` | Looks removed, but wasn't | The row comes back with a message | `crud` |
| Use only the keyboard | Focus is lost after a removal | Focus moves to the heading | `accessibility` |

These pages were written to illustrate the checklists. They are not a recording
of an agent's output. The checklists don't depend on plain HTML either; it keeps
the example free of any framework.

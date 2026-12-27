# Resilience: timeouts, retries, races, concurrency

The failures that reach production are rarely "the code is wrong." They're
"two things happened at once" and "the network is not a function call."

## Every request

- [ ] Has a timeout. A fetch with no timeout can hang forever, and so can the
      spinner on top of it.
- [ ] Is abortable, and is aborted on unmount/navigation.
- [ ] Has a defined retry policy: retry idempotent reads with exponential backoff
      + jitter; do **not** blindly retry writes without an idempotency key.
- [ ] Distinguishes retryable (timeout, 429, 502/503/504) from terminal (400,
      403, 422) failures.
- [ ] Caps total retries and surfaces the failure when exhausted.

## Race conditions to check for

- [ ] **Stale response overwrite.** Type "a", then "ab"; the "a" response returns
      last and renders. Sequence-number or abort previous requests.
- [ ] **Navigation race.** Response for a view the user already left renders into
      the new one.
- [ ] **Double submit.** Guard in the handler, not only via a disabled button —
      keyboard Enter can fire twice before React re-renders.
- [ ] **Concurrent edits.** Two users, or two tabs, save the same record. Detect
      with a version/updated_at and handle the conflict; last-write-wins silently
      is data loss.
- [ ] **Optimistic + refetch.** A background refetch lands mid-optimistic-update
      and reverts the UI.
- [ ] **Rapid toggles.** Toggle on/off/on fast — does the final server state match
      the final UI state?
- [ ] **Delete during edit.** The record is gone when the save arrives. Handle 404
      on write.

## Data consistency

- [ ] After a mutation, every view of that data updates — the list, the detail,
      the count badge, the sidebar. Invalidate by entity, not by screen.
- [ ] Counts and totals come from the same source as the data.
- [ ] Polling/subscriptions don't clobber local unsaved edits.
- [ ] Deleted-elsewhere records are handled where they're still open.

## Rate limits and load

- [ ] Debounce/throttle anything driven by typing, scrolling, or resizing.
- [ ] Batch where you can — N+1 requests in a list render is the classic.
- [ ] Respect `Retry-After`; back off on 429 rather than hammering.
- [ ] Client-side guard on expensive user-triggered operations.
- [ ] Pagination limits enforced server-side; never trust a client `limit`.

## Failure isolation

- [ ] Error boundaries per independent region.
- [ ] A failing third-party widget (analytics, chat, maps) cannot take down the
      page. Load them async and non-blocking.
- [ ] Feature flags let you turn off a broken subsystem without a deploy.
- [ ] Graceful degradation: if the fancy path fails, is there a plain one?

## Observability (so failures are findable)

- [ ] Errors reported to something that isn't the user's console, with enough
      context to reproduce (route, user/tenant ID, request ID) and without PII or
      secrets.
- [ ] A correlation/request ID that appears in both the UI error and the server
      logs.
- [ ] Log the *unexpected*, not every action.
- [ ] Health/status surface for background jobs, queues, and integrations, so
      "is it broken or is it slow" is answerable.

## Performance floors

Not a perf guide — just the ones that read as bugs:

- [ ] No layout shift after load. Reserve space for images, avatars, and async
      content.
- [ ] Interaction responds within 100ms, even if the work is async.
- [ ] Long lists virtualized; large images sized and lazy-loaded.
- [ ] No blocking synchronous work on the main thread during typing or scrolling.
- [ ] Bundle the initial route only; code-split the rest.

## Quick check

Three things to try before calling it done:

1. Block one API in the browser's network tab. Does the rest of the page keep
   working?
2. Click quickly between two items. Does the slower first answer ever replace the
   second?
3. Send the same request twice. Is the result the same as sending it once?

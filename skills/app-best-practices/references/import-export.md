# Import, export, upload, download

## Export

- [ ] Export exists at all. If a user can create data, they can get it out —
      it's a trust feature and often a legal one (GDPR portability).
- [ ] Format choice where it matters: CSV (spreadsheets), JSON (re-import/API),
      PDF (sharing/print), ZIP (bundle with attachments).
- [ ] Scope is explicit: current filtered view vs. everything. Say which, and
      say the row count.
- [ ] Column selection for wide datasets.
- [ ] Filename is meaningful and sortable: `members-2026-07-22.csv`.
- [ ] Small exports download immediately; large ones run in the background and
      email/notify a link when ready (link expires — say when).
- [ ] Progress for long exports; cancellable.
- [ ] The export **round-trips** — what you export can be re-imported. Test it.
- [ ] Timezone and date format stated in the file or a README inside the ZIP.
- [ ] Permission-checked: users export only what they can read.

CSV specifics:
- [ ] UTF-8 with BOM if Excel users matter, otherwise plain UTF-8.
- [ ] Quote fields containing commas, quotes, or newlines; escape quotes by
      doubling.
- [ ] **Prevent CSV injection**: prefix leading `=`, `+`, `-`, `@`, tab, and CR
      with `'`. This is a real vulnerability, not pedantry.
- [ ] Consistent header row; stable column order across exports.
- [ ] Don't let Excel mangle IDs — long numeric IDs and leading zeros need
      quoting or a text hint.

## Import

- [ ] Clear entry point plus a **downloadable template** with example rows.
- [ ] Documented required vs. optional columns and accepted formats.
- [ ] Drag-and-drop **and** a file picker.
- [ ] Validate before committing anything:
      - file type and size
      - parse errors reported with **line numbers**
      - required columns present
      - per-row validation
- [ ] **Preview step**: show the first N parsed rows as they'll be created,
      counts of valid/invalid, and what will be skipped.
- [ ] Column mapping UI when headers don't match, with auto-detection.
- [ ] Duplicate strategy is a user choice: skip / update existing / create anyway.
      Say what the match key is.
- [ ] Partial import allowed ("import the 940 valid rows, skip 60") — with a
      **downloadable error file** containing the failed rows and their reasons so
      the user can fix and re-upload just those.
- [ ] Atomicity decided and stated: all-or-nothing vs. best-effort.
- [ ] Import is undoable, or at least the created batch is identifiable and
      bulk-deletable.
- [ ] Progress with counts for large files; runs in the background past ~10s and
      survives navigation.
- [ ] Summary on completion: created / updated / skipped / failed.
- [ ] Size and row limits are stated **before** the upload, not after it fails.

## File upload

- [ ] Accepted types and max size stated up front; `accept` attribute set.
- [ ] Validate type by content, not just extension, server-side.
- [ ] Per-file progress; multiple files upload in parallel with individual status.
- [ ] Cancel/remove per file, before and during upload.
- [ ] Retry a failed file without redoing the successful ones.
- [ ] Image previews/thumbnails; client-side resize for big images where sensible.
- [ ] Drag-over state on the drop zone; the drop zone is also keyboard/click
      accessible.
- [ ] Paste-to-upload for images where it fits (composers, avatars).
- [ ] Survives navigation, or warns before leaving mid-upload.
- [ ] Server-side: virus scan if user content is shared, strip EXIF from images
      where privacy matters, never serve user uploads from your app's origin,
      randomize stored filenames, enforce size limits at the edge.

## Download

- [ ] Immediate feedback on click — generating large files takes time and users
      click again.
- [ ] Correct `Content-Type` and `Content-Disposition` filename.
- [ ] Signed, expiring URLs for private files; permission checked at generation
      *and* at fetch.
- [ ] Errors surface in the UI, not as a broken download or a blank tab.

## Quick check

Three things to try before calling it done:

1. Export, then import the same file. Do you get the same data, with no
   duplicates?
2. Import a file with one broken row in the middle. Does it say which row and what
   happened to the others?
3. Open the export in a spreadsheet. Are accents, long numbers and dates intact?

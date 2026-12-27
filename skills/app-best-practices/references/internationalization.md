# Internationalization and localization

Retrofitting i18n costs ten times what building it in costs. Even shipping one
language today, these are the decisions that are expensive to reverse.

## Strings that can be translated

- [ ] **Never concatenate a sentence from parts.** `"Deleted " + n + " items"`
      is untranslatable — word order, agreement and plurals all move. One
      message, one key, named placeholders (`{count} of {total}`, not `%s`).
      Same for sentences assembled from dropdown fragments.
- [ ] Keys are semantic (`cart.empty.title`), not the English text — fixing a
      typo must not orphan every translation. Don't reuse one key across
      unrelated screens; two English "Save"s are two words elsewhere.
- [ ] **Every key carries a context note**: where it appears, what the
      placeholders are, whether it's a button or a heading, max length if the
      layout is tight. "Open" is a verb or an adjective; only you know which.
- [ ] Nothing user-visible is a code literal — including error messages, email
      subjects, PDF labels, chart axes, `alt`, `aria-label`, page titles.

## Plurals, gender, selection

- [ ] Use **ICU MessageFormat** (or MessageFormat 2.0, stable under Unicode
      LDML) for any message with a count, gender or branch. Never hand-roll
      `n === 1 ? "item" : "items"`.
- [ ] **CLDR defines six plural categories** — `zero`, `one`, `two`, `few`,
      `many`, `other`. English uses two, Polish four, Arabic all six, Japanese
      one. Storage allows all six per key; `other` is always required.
- [ ] **The number lives inside the plural message**, and you pass the number,
      not a formatted string — selection depends on its visible fraction digits.
      Use ICU `=0` for "No files", not an `if` wrapped around the message.
- [ ] `select` for gender and enum-driven copy so translators own the branch.
      Ordinals use `selectordinal`, with its own category set.

## Layout: expansion, RTL, bidi

- [ ] Assume **+30–40% expansion** from English (a 5-character label can double)
      and shrinkage for CJK. No fixed-width buttons, tabs or table headers sized
      to the English string, no fixed-height boxes around translated text.
- [ ] Test with a pseudo-locale that accents and expands every string — it finds
      hardcoded literals and clipping in one pass.
- [ ] **`lang` and `dir` are set on the root element** and update with locale.
- [ ] **Use logical CSS properties everywhere** — `margin-inline-start`,
      `inset-inline-end`, `padding-inline`, `text-align: start`. Physical
      left/right in layout is a bug in any app that will ever ship RTL. Shadows,
      gradients and transform offsets stay physical — audit both directions.
- [ ] Mirror what has direction — back/forward arrows, chevrons, progress,
      indentation, sliders, drawer side. **Do not mirror** clocks, media
      play/skip, checkmarks, logos or depictions of real objects. Per icon,
      never a blanket flip. Focus and arrow-key order follow reading order.
- [ ] User text of unknown direction gets `dir="auto"` or bidi isolation, so an
      Arabic name in an English sentence doesn't drag the punctuation with it.
      Isolate interpolated values, never `bidi-override` them; numbers, code and
      URLs stay LTR.

## Dates, numbers, currency, units

- [ ] **Never format by string-building.** Use CLDR-backed platform formatters,
      passing locale, calendar and time zone explicitly — for units,
      percentages, file sizes, durations and relative time too.
- [ ] Never show a bare numeric date (`03/04/2026` is two different days on two
      continents). Locale also controls 12h vs 24h, first day of the week, week
      numbering and calendar system; Gregorian is not universal.
- [ ] Separators differ (`1.234,56`), grouping isn't always by three (Indian
      lakh/crore) and digits may not be ASCII. Never `parseFloat` typed input.
- [ ] **Store money as integer minor units plus an ISO 4217 code.** Not every
      currency has two decimals; symbol placement, spacing and negative form are
      locale-dependent; `$` doesn't mean USD. Currency ≠ locale ≠ country.

## Time zones

| Value | Store as |
| --- | --- |
| Something that happened | UTC instant |
| Future scheduled event | wall-clock time + IANA zone, derive UTC on read |
| Birthday, invoice date, holiday | plain date — no time, no conversion |

- [ ] **Store zones as IANA IDs** (`Europe/Berlin`), never fixed offsets, which
      go stale. A future event stored as UTC alone **discards intent** — when a
      government changes DST rules, a 9:00 standup must stay at 9:00. Keep tzdb
      current and recompute derived instants for future events after updates.
- [ ] Handle both DST edges: times that **don't exist** (spring forward) and
      times that occur **twice** (fall back). Some dates have no local 00:00 —
      use half-open ranges (`>= start, < next start`), never `23:59:59`.
- [ ] Show the zone when ambiguity is possible ("3:00 PM CET"), and both zones
      for cross-timezone scheduling. Never render a date in the server's zone.

## Sorting, names, addresses

- [ ] Sort with a **locale-aware collator**, not code-point order ("ch" is one
      letter in Czech). Search matches diacritics loosely: "Jose" finds "José".
- [ ] **Normalize to NFC on input** before storing, comparing or hashing.
      Case-insensitive comparison uses locale-aware folding (Turkish dotless ı,
      German ß) — naive `toLowerCase()` is not an identity check.
- [ ] **One `Full name` field** unless you provably need the parts. Not everyone
      has a given/family split, that order, or more than one word. Never force
      ASCII, auto-capitalize, cap it short, or validate with `[A-Za-z]`.
- [ ] Address: a free-text block plus country beats a US-shaped form. If you
      structure it, **switch field set and labels by country** —
      state/province/prefecture/none, ZIP/postcode/none.
- [ ] Postcodes are not numeric, not fixed-length, not universal — allow empty;
      region isn't required everywhere. Phone: store E.164, collect an explicit
      country code, don't length-check.

## Locale detection and delivery

- [ ] Locale IDs are **BCP 47 tags** (`pt-BR`, `zh-Hant-TW`, `es-419`), matched
      as tags with fallback (`fr-CA` → `fr` → default), never string-compared.
- [ ] Detect from explicit user setting, then account, then `Accept-Language`,
      then geo last — **never geo alone**, and never auto-redirect with no way
      back. **The override persists to the account**, not one device's cookie.
- [ ] The switcher lists languages in their own name ("Deutsch", not "German")
      and is findable without reading the current one. Never flags.
- [ ] **Locale belongs in the URL** (`/de/pricing` or a subdomain) so pages are
      shareable, cacheable and indexable; emit `hreflang` alternates. Locale
      also flows to email, PDFs, exports, push and SMS — not just the app shell.

## Fallbacks, and what not to translate

- [ ] A missing key **renders the source-language string** — never the raw key,
      never blank, never `undefined` — and is reported so gaps get found. Fall
      back per key, not per file. No flash of keys on first paint.
- [ ] Don't translate brand and product names, code, API identifiers, enum
      values, log lines, URLs, file extensions, or user-generated content.
- [ ] Machine-readable payloads (`import-export.md`): CSV headers used
      as keys, JSON fields and API values stay canonical. Localize the *label*,
      export the *value*.

Wording and tone: `content-and-microcopy.md`. Language attributes and
screen-reader naming: `accessibility.md`.

## Quick check

Three things to try before calling it done:

1. Make every string 40% longer. Does anything overlap, wrap badly or get cut off?
2. Set the device to a time zone on another day. Are dates and deadlines still
   right?
3. Switch to a right-to-left language. Do the layout and the arrows flip?

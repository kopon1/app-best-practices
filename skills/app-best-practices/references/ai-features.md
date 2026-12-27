# AI / LLM features

> For Claude-specific model IDs, pricing, params, and SDK usage, use the
> `claude-api` skill. This file is about product behavior around a model.

## Getting structured output

Ranked by reliability. Use the highest one your provider supports.

1. **Constrained/structured output** — a schema the provider enforces. Use this
   whenever available. No parsing, no retry loop.
2. **Tool/function calling** — the model calls a tool with typed arguments.
   Nearly as reliable, and it's what tool-capable models are trained on.
3. **JSON mode** — valid JSON guaranteed, schema not.
4. **Prompt-and-parse** — last resort.

Never regex out of a prose response when option 1 or 2 exists.

## Parsing rules (when you must parse)

"Parsing the response" means two different jobs — do both. This section is
extracting *data* from the output. Displaying the *prose* safely is
**Rendering model output** below.

- [ ] **Validate against a schema after parsing.** "It parsed as JSON" is not
      "it has the fields I need." Type-check every field you read.
- [ ] Strip markdown fences (` ```json … ``` `) before parsing — models add them
      even when told not to.
- [ ] Handle preamble/postamble ("Sure! Here's the JSON:"). Extract the outermost
      balanced `{…}` / `[…]` rather than trusting the whole string.
- [ ] Never `eval`. Never trust the output as code, HTML, SQL, a shell command,
      or a file path.
- [ ] Retry on parse failure **once or twice**, feeding the validation error back
      into the prompt. Cap it — an infinite repair loop burns money.
- [ ] After the retry cap, fail gracefully with a user-visible message and log
      the raw output. Don't crash and don't render garbage.
- [ ] Guard against truncation: if the response hit the max-token limit, the JSON
      is incomplete. Detect the stop reason and handle it as its own case.
- [ ] Enums: validate membership, don't trust. Map unknown values to a default
      and log.
- [ ] Numbers arrive as strings sometimes. Coerce deliberately.
- [ ] Empty/refusal responses are a normal case, not an exception.

## Streaming UX

- [ ] Stream by default for anything over ~2s. Perceived latency is the product.
- [ ] Show something before the first token: "Thinking…", a shimmer, or the
      user's own message echoed.
- [ ] Render partial markdown safely — an unclosed code fence or `**` must not
      corrupt the layout. Render incrementally with a tolerant parser.
- [ ] **Stop** button that actually aborts the request, and keeps the partial
      output.
- [ ] Auto-scroll while streaming — see **Scroll & jump-to-latest** below. This
      is the single most-botched part of a chat UI.
- [ ] Disable/queue send while a response is streaming; make the state obvious.
- [ ] Handle mid-stream failure: keep what arrived, show an error, offer retry.
- [ ] Streaming tool calls / thinking blocks get their own visual treatment —
      don't dump raw protocol into the message.
- [ ] Reconnect/resume if the transport drops, or at minimum don't lose the
      partial.

## Scroll & jump-to-latest

Long chats and any append-at-the-bottom log (activity feeds, terminal output,
build logs) need this. Getting it wrong is why chat UIs feel hostile: the page
yanks you back down while you're trying to read something from five minutes ago.

The rule: **auto-scroll is a mode, and the user owns it.**

- [ ] Track a `stickToBottom` flag. It starts `true`.
- [ ] Any upward scroll gesture from the user sets it `false` — immediately, on
      the first wheel/touch event, not after a threshold.
- [ ] Scrolling back to within a small threshold of the bottom (~40–80px) sets it
      `true` again, and the button disappears.
- [ ] New content only auto-scrolls when `stickToBottom` is `true`.
- [ ] Distinguish *user* scrolls from *programmatic* ones, or your own
      auto-scroll will cancel its own sticky mode. Set a flag around programmatic
      scrolls, or compare against the last known scrollTop.
- [ ] **Jump-to-latest button** appears whenever `stickToBottom` is `false` and
      there's content below the viewport:
      - Floating, above the composer, horizontally centered or bottom-right.
      - A down-chevron; add a count badge when new messages arrived while the
        user was scrolled up ("3 new").
      - Click scrolls to the bottom and re-enables sticky mode.
      - Smooth scroll for short distances, instant jump for long ones — a
        3-second smooth-scroll through 200 messages is worse than a jump.
      - Keyboard reachable, `aria-label="Jump to latest"`.
      - Hidden entirely when already at the bottom. It must not sit on top of
        the composer or the last message.
- [ ] Content that grows *above* the viewport (loading older messages on scroll
      up) must preserve scroll position — anchor to a known element, don't let
      the view jump.
- [ ] Streaming a tall response shouldn't fight the user: the content grows
      continuously, so the "am I at the bottom" check must tolerate the height
      changing between frames.
- [ ] On opening an existing conversation, jump to the bottom **without**
      animating through the whole history.
- [ ] Restore scroll position when returning to a conversation the user had
      scrolled up in.
- [ ] Respect `prefers-reduced-motion` — instant scroll instead of smooth.

## Rendering model output

Distinct from parsing: parsing is extracting data, this is displaying prose.

- [ ] Markdown rendered, not shown raw — headings, lists, bold, links, tables.
- [ ] **Sanitize.** Model output can contain HTML, `<script>`, `javascript:`
      URLs, and data URIs. Run it through a sanitizer with an allowlist. Treat it
      exactly as you'd treat another user's comment.
- [ ] Incomplete markdown during streaming renders gracefully — an unterminated
      code fence, table, or `**` must not break the layout or flicker the whole
      message on every token.
- [ ] Code blocks: language label, syntax highlighting, copy button, horizontal
      scroll inside the block (never widen the page), preserved whitespace.
- [ ] Long unbroken strings (URLs, hashes, base64) wrap or scroll — they must not
      blow out the container width.
- [ ] Links open deliberately (new tab + `rel="noopener noreferrer"`), and
      model-generated links are visibly distinguishable from your app's own
      navigation. Consider not auto-linking at all for untrusted contexts.
- [ ] Tables scroll horizontally in their own container.
- [ ] Math/LaTeX, mermaid, or images only if you actually support them —
      otherwise show the source text rather than a broken render.
- [ ] Text is selectable, and copying a message copies clean markdown or plain
      text, not the rendered DOM with stray artifacts.
- [ ] Very long responses: collapse with "Show more" past some height, and keep
      the collapse from hiding the end of a streaming response.

## Chat / conversation surfaces

- [ ] The user's input is preserved if the request fails — never clear the box
      until the send succeeds.
- [ ] Retry / regenerate on any assistant message.
- [ ] Edit-and-resend a user message (and decide what happens to messages after
      it — usually branch or truncate; say which).
- [ ] Copy button per message and per code block.
- [ ] Conversation persists across refresh; new-chat is one click.
- [ ] History is listed, searchable, renameable, deletable.
- [ ] Long conversations: context-limit strategy is explicit (truncate oldest,
      summarize, or refuse) and the user is told when it kicks in.
- [ ] Timestamps and model attribution on messages where it matters.
- [ ] Empty state with example prompts — the highest-leverage empty state in the
      app.

## Composer input: paste, attachments, images

The composer is where users spend their attention. Three input paths must all
work and converge on the same attachment list.

- [ ] **Paste an image from the clipboard** (`Cmd/Ctrl+V`). Screenshot →
      paste → send is the single most common multimodal flow, and it's the one
      most often missing. Read image items off the paste event before falling
      back to text.
- [ ] **Drag and drop** onto the composer *and* onto the whole conversation area,
      with a visible drop-target state on drag-over. Dropping a file anywhere
      near the chat should work.
- [ ] **File picker** button — the accessible path, and the only one that works
      on most mobile keyboards.
- [ ] Paste of large text: offer to attach it as a file instead of flooding the
      composer with 4,000 lines. Show it as a chip.

Attachment handling:

- [ ] Thumbnail preview for images, filename + icon + size for other files.
- [ ] Remove an attachment before sending — an × on each chip.
- [ ] Multiple attachments supported, with a stated max count.
- [ ] Upload starts on attach, not on send, with per-file progress; send is
      disabled (with a reason) until uploads finish.
- [ ] Failed upload is retryable individually and doesn't block the others.
- [ ] Type and size limits stated **before** the attempt; reject with a specific
      message ("PNG, JPEG, WebP and PDF up to 10MB").
- [ ] Client-side downscale of huge images — a 12MP screenshot wastes tokens,
      money, and seconds for no accuracy gain.
- [ ] **Check the model actually accepts the modality.** If the selected model is
      text-only, disable the attach button with an explanation or offer to switch
      models — don't let the user attach an image and fail at send time.
- [ ] Non-image files: say what you do with them (extract text? send as-is?
      unsupported?). PDFs, CSVs, and code files each need a decided path.
- [ ] Attachments render in the sent message, and stay visible in history.
- [ ] Sensible cost signal if images are expensive on your plan.
- [ ] Strip EXIF (location data) from user images before storing or sending.
- [ ] Attachments are permission-scoped in storage — a chat image must not be a
      guessable public URL.

Composer behavior:

- [ ] Auto-growing textarea with a max height, then it scrolls.
- [ ] Enter sends / Shift+Enter newlines (or the inverse — pick one, and make it
      a setting if your users are split).
- [ ] Draft persists per-conversation across navigation and refresh.
- [ ] Focus returns to the composer after a response completes.

## Trust and correctness

- [ ] Label AI-generated content. Users must never be unsure whether a human or a
      model wrote something. This is now a **legal duty in the EU**, not just
      good manners — EU AI Act Article 50 requires disclosure that a user is
      interacting with an AI system, and marking of synthetic content. See
      `legal-and-compliance.md` for the obligations and dates.
- [ ] Cite sources for RAG/retrieval answers, linked to the actual source.
- [ ] Say "I don't know" — design for it. A UI with no failure affordance
      pressures the prompt into confident wrong answers.
- [ ] Confidence signals where you have them; never fabricate a confidence score.
- [ ] **Human-in-the-loop before consequences.** Anything that sends an email,
      spends money, writes to a customer record, deletes, or posts publicly gets
      a review step. Show the exact action before executing it.
- [ ] Feedback affordance (thumbs / report) that goes somewhere real.
- [ ] Never auto-apply AI edits to user data without a diff and an undo.
- [ ] Don't hide that a feature is best-effort — set expectations in the copy.

## Safety

- [ ] Treat model output as untrusted input. Sanitize before rendering HTML;
      never auto-execute generated code, SQL, or shell.
- [ ] Prompt injection: content fetched from the web, uploaded files, and other
      users' text can contain instructions. Keep it clearly delimited from your
      instructions, and never let it escalate the model's tool permissions.
- [ ] Don't send secrets, keys, or unnecessary PII into prompts. Redact.
- [ ] Server-side only for API keys. A key in the client is a leaked key.
- [ ] Rate limit and cap per-user spend; abuse of an LLM endpoint is expensive.
- [ ] Log prompts/responses for debugging only with a retention policy and
      awareness of what's in them.

## Cost, limits, and failure

- [ ] Timeouts on every call, with a retry policy (exponential backoff, jitter).
- [ ] Handle 429 and overloaded errors distinctly from 500s — back off, tell the
      user it's temporary.
- [ ] Cap max tokens; know what happens when you hit it.
- [ ] Show usage/quota to the user if they have one, and warn before they hit it.
- [ ] Fallback path: a smaller/faster model, a cached answer, or a graceful
      "unavailable right now" — not a blank screen.
- [ ] Cache/dedupe identical requests where semantics allow.
- [ ] Track cost per feature. It's the thing that surprises teams.
- [ ] Streaming errors after a 200 status are a real case — the HTTP status
      already succeeded. Handle errors in the stream body.

## Quick check

Three things to try before calling it done:

1. Ask something that needs a long answer and press Stop halfway. Does the partial
   answer stay?
2. Turn off the network mid-answer. Is there a clear way to retry without
   retyping?
3. Ask for something the app can't do. Does it say so instead of inventing an
   answer?

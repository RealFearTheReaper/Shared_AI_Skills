---
name: universal-discord-output
license: MIT
description: Formats Discord messages, forum posts, announcements, FAQs, and downloadable .md/.txt attachments using Discord-supported Markdown, clean embed-free links, exact character-limit tracking, and one-click copy delivery. Use whenever drafting, editing, or reformatting any Discord post, forum thread, changelog, or Discord text attachment.
---
# Universal Discord Output

Draft clean, paste-ready Discord messages, forum posts, FAQs, and `.md`/`.txt` attachments that render properly in Discord without broken Markdown, unwanted link embeds, or character-limit overflows.

## When to Use

- Drafting or editing a Discord channel message, announcement, FAQ, or changelog.
- Writing a Discord Forum post (including its title and starter message).
- Creating a downloadable `.md` or `.txt` file meant to be attached and previewed inline in Discord.

## Formatting Rules

### 1. Discord-Supported Markdown & Compact Line Breaks
- Use only Markdown that Discord actually renders: `#`, `##`, `###` headers, `-#` subtext, `-` bullets with 2-space nested indents, numbered lists (`1.`), `>` and `>>>` blockquotes, `**bold**`, `*italics*`, `__underline__`, `~~strikethrough~~`, inline `code`, fenced code blocks, and `||spoilers||`.
- Never use `####` headers, Markdown pipe tables, or `---` horizontal rules, because Discord renders them as raw characters.
- Use single line breaks (`\n`) with zero blank lines around headers, bullets, and `-#` subtext. Discord already adds vertical padding around those elements, so extra blank lines create awkward double spacing on paste.

### 2. Clean Links & Embed Control
- Never add unrequested citation URLs or rewrite URLs into search-engine redirect links.
- Wrap literal URLs in angle brackets (`<https://example.com>` or `[label](<https://example.com>)`) to suppress link-preview embeds and prevent chat UIs from mangling URLs.

## Character & File Limits

- **Standard messages:** Target `<= 1,900` characters (hard limit: `2,000`), counting all raw Markdown syntax, URLs, and line breaks (using a small buffer avoids Windows CRLF paste overflows).
- **Nitro messages:** Target `<= 3,850` characters (hard limit: `4,000`) only when the user specifies Nitro.
- **Forum post titles:** Keep strictly `<= 100` characters.
- **Exact counts & clean splits:** State the exact character count with every draft. If a draft exceeds the limit, split it cleanly at a section heading rather than mid-paragraph.
- **Attachments:** Keep `.md` or `.txt` attachments under `50 KB` when Discord's inline text preview is desired (file upload caps are `10 MB` standard, `50 MB` Nitro Basic, `500 MB` Nitro).

## Delivery & Copyability

- **In chat:** Wrap raw Discord drafts inside a fenced code block so the user can copy with one click while keeping all Markdown syntax intact.
- **Nested code blocks:** If the Discord draft itself contains a triple-backtick code block (` ``` `), wrap the outer chat copy block in four backticks (` ```` `) so the fence does not break.
- **File downloads:** When delivering a `.md` or `.txt` attachment, save it as raw UTF-8 (without BOM) plain text rather than a rich-text document or web preview that alters line breaks or links.

## Voice & Readability

- Put the practical takeaway in the first sentence in plain language.
- Skip AI filler (`BLUF`, `Key Takeaways`, `In conclusion`, `delve`, `crucial`) and stiff transitions (`Furthermore`, `Moreover`, `Not only X, but also Y`).
- Keep punctuation natural and easy to scan in a chat window.

## Gotchas

- Do not assume the user has Discord Nitro; default to the `2,000`-character cap unless told otherwise.
- Do not forget that masked links `[label](<https://...>)` count the full URL characters toward Discord's character limit, not just the visible label.
- Always double-check that no `####` headings, pipe tables, or `---` dividers slipped into converted notes or changelogs.

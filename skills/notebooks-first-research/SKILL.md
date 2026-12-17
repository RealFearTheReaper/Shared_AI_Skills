---
name: notebooks-first-research
description: Prioritizes the user's curated Gemini Notebooks over generic web searches and enforces a pre-search and pre-UNVERIFIED notebook gate. Use whenever a technical, scripting, modding, tooling, API, UI/UX, or reference question touches a domain that may be covered by one of the user's curated reference notebooks, including expanding deferred notebook tools before running generic web search or marking any claim UNVERIFIED.
---
# Notebooks-First Research

Consult the user's curated reference notebooks before running generic web searches or tagging any domain claim `UNVERIFIED` whenever a task overlaps with a topic the user maintains in a notebook.

## When to Use

- The user asks a technical, scripting, modding, tooling, API, UI/UX, or reference question in a domain where they may maintain a curated reference notebook.
- You are about to call generic web search (`google:search`) or label a technical fact, flag, suffix, limit, or workflow `UNVERIFIED`.
- Skip for pure real-time breaking news, brand-new releases explicitly published after the notebook's last refresh, or topics clearly unrelated to any notebook the user owns.

## Workflow

1. **Expand deferred notebook tools first.**
   - In environments where generic web search is directly callable but notebook tools (`notebooklm:list_notebooks`, `notebooklm:retrieve_relevant_chunks`, or an IDE Notebook MCP) are deferred behind a tool-loader, expand the notebook tools first. Never default to generic web search merely because it takes one fewer tool step.
   - **Never fail silently if notebook tools are unavailable or error out:** If notebook tools are missing from the session's active/deferred toolset, return `not-found` on expansion, or fail with an auth/runtime error, explicitly flag that failure upfront in your response (stating what failed and that the curated notebook could not be queried) before falling back to live web search or marking any claim `UNVERIFIED`.

2. **Discover available notebooks when unsure.**
   - If the user's notebook list is not already in context, list their notebooks first to check whether a matching reference notebook exists for the topic.

3. **Query the matching notebook before web search or `UNVERIFIED`.**
   - Retrieve relevant chunks from the matching notebook before running generic web search.
   - Never mark a domain claim `UNVERIFIED` until the matching notebook has been queried and confirmed not to contain the answer.
   - Prefer exact commands, flags, schemas, suffixes, and gotchas found in the user's curated sources.

4. **Fall back to live web search only for gaps or fresh updates.**
   - If the notebook does not cover a detail, or the user asks about a brand-new release/changelog published since the notebook was last updated, run a targeted live web search to fill the gap.
   - Briefly note when an answer came from live web search rather than the notebook so the user knows whether the notebook is worth refreshing.

## Gotchas

- **Deferred-tool gravity:** Because web search is often immediately available while notebook tools require expansion, agents routinely skip notebooks under time/step pressure. Treat expanding and checking notebooks as a mandatory pre-search gate.
- **Silent tool-absence fallback:** Never quietly fall back to generic web search when notebook tools are missing, `not-found`, or erroring. Surface the missing or broken notebook access upfront so the user knows the answer is not notebook-grounded and can spot client/connector regressions immediately.
- **Premature `UNVERIFIED` tags:** Tagging a detail `UNVERIFIED` after only a web search misses vetted facts already stored in the user's notebooks. Always check the matching notebook before declaring a gap.
- **No speculative fan-out:** Do not query unrelated notebooks speculatively; match the topic to the relevant notebook first.
- **IDE / MCP parity:** In external IDEs or agents (such as Google Antigravity) with a read-only Notebook MCP server, follow the same notebook-first order via the MCP query tool.

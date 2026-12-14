---
name: notebooks-first-research
description: Prioritizes curated Gemini Notebooks over generic web searches, enforces expanding deferred notebook tools before calling web search, and blocks UNVERIFIED labels until matching notebooks have been checked. Use whenever a question, troubleshooting task, scripting task, or technical lookup touches a domain covered by a curated notebook.
---
# Notebooks-First Research

Consult curated Gemini Notebooks before running generic web searches whenever a task overlaps with a maintained reference notebook.

## When to Use

- The user asks a technical, scripting, tooling, API, or reference question in a domain covered by a curated Gemini Notebook.
- You want grounded answers pulled from vetted primary docs rather than noisy or outdated web snippets.
- Skip for pure real-time news, brand-new releases published after the notebook's last refresh, or topics clearly unrelated to any available notebook.

## Workflow

1. **Discover available notebooks when unsure.**
   - If the notebook list is not already in context, list available notebooks first to see whether a matching reference notebook exists.

2. **Deferred-Tool Expansion Gate (Mandatory Before Web Search).**
   - In environments where generic web search is directly callable but notebook tools (`notebooklm:list_notebooks`, `notebooklm:retrieve_relevant_chunks`, or an IDE Notebook MCP) are deferred behind a tool-loader, expand and invoke the notebook tools **before** calling generic web search.
   - Never default to generic web search just because it takes one fewer tool step.

3. **Query the matching notebook first.**
   - Retrieve relevant chunks from the matching notebook before calling generic web search.
   - Prefer exact commands, flags, schemas, and gotchas found in the curated sources.

4. **Pre-`UNVERIFIED` Gate.**
   - Never mark a technical fact, flag, suffix, limit, or workflow `UNVERIFIED` until the matching curated notebook has been queried and confirmed not to contain the answer.

5. **Fall back to live web search only for gaps or fresh updates.**
   - If the notebook does not cover a detail, or the user asks about a brand-new release/changelog published since the notebook was last updated, run a targeted live web search to fill the gap.
   - Briefly note when an answer came from live web search rather than the notebook so the user knows whether the notebook is worth refreshing.

## Gotchas

- **Deferred-tool gravity:** Do not skip notebook lookup just because a generic web search is immediately callable or feels one tool call shorter; curated notebooks exist specifically to avoid noisy or stale third-party results.
- Do not query unrelated notebooks speculatively; match the topic to the relevant notebook first.
- If using an external IDE or agent (such as Google Antigravity) with a read-only Notebook MCP server, follow the same notebook-first order via the MCP query tool.

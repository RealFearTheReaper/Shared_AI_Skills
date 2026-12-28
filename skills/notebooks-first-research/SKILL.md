---
name: notebooks-first-research
license: MIT
description: Prioritizes the user's curated Gemini Notebooks over generic web searches and enforces a pre-search and pre-UNVERIFIED notebook gate across native Notebook tools, IDE Notebook MCP servers, local Desktop NotebookBridge FTS5/File-IPC mirrors, and synced _Notebook_Mirrors cloud digests before running generic web search or marking any claim UNVERIFIED.
---
# Notebooks-First Research

Consult the user's curated reference notebooks before running generic web searches or tagging any domain claim `UNVERIFIED` whenever a task overlaps with a topic the user maintains in a notebook.

## When to Use

- The user asks a technical, scripting, modding, tooling, API, UI/UX, or reference question in a domain where they may maintain a curated reference notebook.
- You are about to call generic web search (`google:search`) or label a technical fact, flag, suffix, limit, or workflow `UNVERIFIED`.
- Skip for pure real-time breaking news, brand-new releases explicitly published after the notebook's last refresh, or topics clearly unrelated to any notebook the user owns.

## Workflow

1. **Resolve the highest-fidelity notebook path available (4-tier ladder).**
   - **Tier 1 - Native Notebook capability, deferred loader, or connected MCP:** In runtimes where notebook tools (`notebooklm:list_notebooks`, `notebooklm:retrieve_relevant_chunks`, or a connected IDE Notebook MCP server such as `notebook_list` / `notebook_query`) sit behind a built-in Notebook capability/skill or deferred tool-loader, unlock and check them first. Never skip to generic web search merely because it takes one fewer tool step.
   - **Tier 2 - Local Desktop `NotebookBridge` (full raw sources + live File-IPC, zero network prompts):** In desktop Task-mode runtimes where built-in `notebooklm:*` tools and MCP servers are absent, check whether a connected local `NotebookBridge` folder exists (`C:\Users\*\NotebookBridge\notebook_bridge_core.py` on Windows or `~/NotebookBridge/notebook_bridge_core.py` on macOS/Linux) and invoke it with `RequiresNetworkAccess: false` using its local `venv` Python (`venv\Scripts\python.exe` or `venv/bin/python`):
     - Discover notebooks: `notebook_bridge_core.py list`
     - Fast BM25 chunk retrieval across all raw sources (`< 5 ms`): `notebook_bridge_core.py search --notebook "<slot|slug|uuid|title>" --query "<terms>" --limit 8` (and `source --source-id "<uuid>"` when full raw document context is needed).
     - Live cloud Notebook RAG synthesis via host File-IPC watcher (when cross-chunk synthesis or freshly added sources are needed): `notebook_bridge_core.py ask-live --action query --notebook "<slot|slug|uuid|title>" --query "<question>" --timeout 90`
   - **Tier 3 - Synced `_Notebook_Mirrors` cloud digest fallback (if available):** If Tiers 1 and 2 are unavailable while cloud Drive tools are active, check `_Notebook_Mirrors` (`notebooks_registry.json`, `INDEX.md`, and the matching domain mirror file) before falling back to web search, and note upfront that the answer used the compact Drive mirror digest rather than full raw notebook sources.
   - **Tier 4 - Explicit failure disclosure before web fallback:** Only if Tiers 1-3 are all absent, `not-found`, or erroring, explicitly flag that failure upfront in your response (stating what failed and that curated notebooks could not be queried) before falling back to live web search (`google:search`) or marking any claim `UNVERIFIED`.

2. **Discover available notebooks when unsure.**
   - If the user's notebook list is not already in context, list their notebooks first (via Tier 1 `list_notebooks` / `notebook_list`, Tier 2 `notebook_bridge_core.py list`, or Tier 3 `notebooks_registry.json`) to confirm whether a matching reference notebook exists.

3. **Query the matching notebook before web search or `UNVERIFIED`.**
   - Retrieve relevant chunks or live synthesis from the matching notebook before running generic web search.
   - Never mark a domain claim `UNVERIFIED` until the matching notebook has been queried and confirmed not to contain the answer.
   - Prefer exact commands, flags, schemas, suffixes, and gotchas found in the user's curated sources.

4. **Fall back to live web search only for gaps or fresh updates.**
   - If the notebook does not cover a detail, or the user asks about a brand-new release/changelog published since the notebook was last updated, run a targeted live web search to fill the gap.
   - Briefly note when an answer came from live web search rather than the notebook so the user knows whether the notebook is worth refreshing.

5. **Curate both local context and upstream manuals when building new technical notebooks.**
   - Pair local schemas, configs, and failure postmortems with authoritative upstream specs, official manuals, and troubleshooting guides so the notebook serves as a self-contained expert reference.

## Gotchas

- **Loader & deferred-tool gravity:** Because web search is often immediately available while notebook tools require loading a built-in Notebook capability, expanding deferred tools, or running `notebook_bridge_core.py`, agents routinely skip notebooks under time/step pressure. Treat the 4-tier notebook check as a mandatory pre-search gate.
- **Zero-popup sandbox execution on Desktop:** When calling `notebook_bridge_core.py` (`list`, `search`, `source`, or `ask-live`) from a desktop sandbox, always keep `RequiresNetworkAccess: false`; both the local SQLite FTS5 index and the host File-IPC watcher operate purely over local files without triggering network approval prompts.
- **Silent tool-absence fallback:** Never quietly fall back to generic web search when all notebook tiers are missing or erroring, and never present a Tier 3 summary-digest hit without noting that full raw sources were not queried.
- **Premature `UNVERIFIED` tags:** Tagging a detail `UNVERIFIED` after only a web search misses vetted facts already stored in the user's notebooks. Always check the matching notebook before declaring a gap.
- **No speculative fan-out:** Do not query unrelated notebooks speculatively; match the topic to the relevant notebook first.
- **IDE / MCP parity:** In external IDEs or agents (such as Google Antigravity) with a read-only Notebook MCP server, follow the same notebook-first order via the MCP query tool.

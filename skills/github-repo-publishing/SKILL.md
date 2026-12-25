---
name: github-repo-publishing
license: MIT
description: Enforces GitHub repository publishing and release best practices, including public-only Two-Layer Plain-English READMEs, brief no-fluff changelogs, LICENSE and .gitignore files, GitHub About descriptions and topics, SemVer tags, GitHub Releases, public skill Cold-Start Stranger portability checks, 1-tap GitHub Actions workflow_dispatch publishing, and safe PowerShell 7 Git/gh CLI commands. Use whenever initializing, updating, renaming, tagging, or publishing any GitHub repository, GitHub Pages site, public Agent Skill, or release, or whenever preparing files to push to GitHub.
---
# GitHub Repo Publishing

Ensure every GitHub repository setup, update, rename, and release follows clean public-repo standards with brief, no-fluff documentation, self-contained public skills, 1-tap mobile/remote publishing via GitHub Actions, and safe PowerShell 7 (`pwsh`) execution.

## When to Use

- Creating, initializing, or renaming a GitHub repository or GitHub Pages site.
- Publishing new files, skills, tools, or updates to an existing GitHub repository.
- Tagging a versioned release or writing a repository `CHANGELOG`.
- Auditing a repository or public Agent Skill before making it public or sharing its link.

## Publishing Checklist

1. **Consult local reference notebooks first if available.**
   - Before searching the web for `git`, `gh` CLI, SemVer, or GitHub Release details, query your Git/PowerShell reference notebook if available, falling back cleanly to official GitHub and Git documentation otherwise.

2. **Keep every repository file strictly public-ready.**
   - Never include author-only or maintainer publishing commands, private OS usernames, Drive IDs, tokens, or local machine paths inside public `README`, `CHANGELOG`, `SKILL`, or template files.
   - Keep maintainer commands strictly in chat or in a separate local script outside the committed repo tree.

3. **Enforce Public Skill Portability ("Cold-Start Stranger Test") automatically.**
   - **Self-Contained Invariants:** Verify that a brand-new user with zero saved memories and zero custom instructions gets every core workflow, guardrail, and verification gate directly from `SKILL.md` and `references/`.
   - **Portable Companion Templates:** Whenever a skill pairs with a global rule, workflow, or config, ship an anonymized, ready-to-drop template inside `skills/<skill-name>/templates/` and document it in `README`.
   - **Graceful Degradation for Optional Tooling:** Whenever a skill references optional tools (such as a reference notebook, MCP server, or cloud folder), phrase it as *"if available"* and provide a standalone fallback.
   - **Installer-Readable `license:` Frontmatter (`arXiv:2612.36540`):** Always declare an explicit SPDX `license:` field (such as `license: MIT`) inside every published `SKILL.md` YAML frontmatter matching the repository's root `LICENSE` file, and screen bundled/third-party skills against `AGPL`/`GPL`/`CC-NC`/proprietary conflicts before commercial or MIT combination.

4. **Include the core repository baseline files on initial setup.**
   - `README`: Two-Layer Plain-English structure - open with a plain-English problem/payoff hook (`<= 22` words/sentence average, max 2-word noun stacks, zero scope-narrowing examples), followed by structured technical tables, quick-start commands, and deep specs below. Avoid raw horizontal rules (`---`) that fragment short sections.
   - `CHANGELOG`: Brief, no-fluff Keep a Changelog format (`## [vX.Y.Z] - YYYY-MM-DD` with short `Added` / `Changed` / `Fixed` bullets using 1-byte ASCII `-` hyphens and zero Unicode em/en-dashes).
   - `LICENSE`: MIT License by default for open tools and skills unless another license is specified.
   - `.gitignore`: Exclude OS, editor, and backup noise (`Thumbs.db`, `desktop.ini`, `.DS_Store`, `*.bak*`, `.vscode/`).

5. **Set GitHub repository metadata (never leave About blank).**
   - Set a clear 1-line plain-English description (`<= 160` chars so GitHub repo cards never truncate, zero literal backticks since GitHub renders them raw, and Scope-Preserving so universal tools never sound limited to 1-2 examples), homepage URL (when Pages is enabled), and relevant topics via `gh repo edit --description "..." --homepage "..." --add-topic ...`.

6. **Use clean commits, SemVer tags, and GitHub Releases for milestones.**
   - Write short, imperative commit messages (`Add ...`, `Fix ...`, `Update ...`).
   - Update `CHANGELOG` on every meaningful release, tag with SemVer (`v1.0.0`, `v1.1.0`, `v1.1.1`), and publish a matching GitHub Release (`gh release create vX.Y.Z --title "vX.Y.Z" --notes "..."` with zero em/en-dashes in release notes).

7. **Choose the lowest-friction publish channel for the user's device.**
   - **At a desktop/laptop:** Use hardened PowerShell 7 (`#Requires -Version 7.0`, `$ErrorActionPreference = 'Stop'`, `$PSNativeCommandUseErrorActionPreference = $false`, `Test-Path -LiteralPath`, `git -C <repo>`, explicit `$LASTEXITCODE` checks, UTF-8 without BOM writes, zero `-NoProfile` flags). Pause 3-4 seconds (with one retry) between `gh pr create` and `gh pr merge` to avoid transient GitHub GraphQL mergeability races.
   - **From a phone/tablet (1-Tap GitHub Actions Publisher):** Drop `templates/publish-skill.yml` into `.github/workflows/publish-skill.yml` once. Afterward, generate a single gzip+base64 JSON bundle (`payload_b64`) containing `version`, `skill_name`, `readme_row`, `changelog_bullets`, `release_notes`, and `files[]`. The user opens **Actions > Publish Skill > Run workflow**, pastes `payload_b64`, and taps **Run workflow** - GitHub's runner automatically runs a public hygiene scan, writes all files, updates `README` and `CHANGELOG`, commits (direct or PR mode), tags SemVer, and publishes the GitHub Release using the built-in `GITHUB_TOKEN`.

## Gotchas

- Keep `CHANGELOG` entries tight and factual; 1 line per change, no marketing language or filler summaries.
- **GitHub Pages Repo Rename Caveat:** Renaming a repository redirects git/web traffic, but GitHub Pages project URLs return `HTTP 404` immediately; update canonical links and `--homepage` right away.
- **Avoid multi-click browser publishing when a workflow exists:** Multi-file GitHub Web UI edits require separate confirmations for every commit, PR, merge, and release. Prefer the 1-tap `workflow_dispatch` action for phone/remote publishing.

## Invariants (Do Not Break)

- **Public-Only Repo Hygiene:** Never commit private usernames, local paths, Drive Folder IDs, tokens, or maintainer-only publish commands inside public repo files.
- **Public Skill Portability (Cold-Start Stranger Test):** Every published skill must be self-contained without private memories/instructions, include anonymized companion `templates/` when paired with global rules or workflows, and gracefully degrade optional tooling ("if available").
- **Complete Repo Metadata, Plain-English Entry & SemVer Releases:** Every public repository must carry a Two-Layer Plain-English `README`, Keep-a-Changelog `CHANGELOG`, `LICENSE` (MIT default), `.gitignore`, populated GitHub About description (`<= 160` chars, zero literal backticks, Scope-Preserving) and topics, and matching SemVer tag + GitHub Release.

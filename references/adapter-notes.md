# Codex Adapter Notes

## Source Shape

The upstream repository is a Claude Cowork / Claude Code plugin collection, not a native Codex skill package. The bundled files remain useful because the individual `SKILL.md` files are plain markdown workflows with frontmatter, and the command files are reusable prompt recipes.

## How To Translate Upstream Constructs

- Treat upstream `plugins/vertical-plugins/*/skills/*/SKILL.md` files as the authoritative domain playbooks.
- Treat upstream `plugins/*/commands/*.md` files as prompt recipes. Codex does not expose Claude slash commands from this package, so run the command instructions manually.
- Treat upstream `plugins/agent-plugins/*/agents/*.md` files as named end-to-end playbooks. Read an agent file when the user asks for the named workflow, then read the listed skill files.
- Treat `.mcp.json` files as connector manifests only. Do not claim access to FactSet, Daloopa, S&P Global, LSEG, PitchBook, Morningstar, or other providers unless matching MCP tools are installed and authenticated in the current Codex session.
- Treat Office JS instructions as relevant only when Codex is actually operating inside an Office add-in environment. For local artifact generation, prefer ordinary workspace tooling such as Python/openpyxl, Node, or existing document/spreadsheet skills.

## Financial Safety

- Do not present outputs as investment, legal, tax, or accounting advice.
- Stage financial models, memos, reconciliations, onboarding checks, and research notes for qualified human review.
- Cite each hardcoded financial input and flag missing source data as `[UNSOURCED]`.
- Preserve formulas in generated spreadsheets wherever the upstream workflow requires formulas over hardcoded calculations.
- Stop for user review at the checkpoint moments specified by the upstream skill, especially before building downstream model sections.

## Practical Codex Workflow

1. Open `references/source-index.md` and identify the smallest relevant upstream skill, command, or agent playbook.
2. Read only the selected upstream file and any file it explicitly references.
3. Check whether required data connectors are actually available in the current tool list.
4. If connectors are unavailable, ask for user-provided data or use public/user-approved sources with explicit caveats.
5. Produce editable artifacts in the workspace, not final signed-off advice.

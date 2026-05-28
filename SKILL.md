---
name: anthropic-financial-services
description: Financial-services workflow adapter for Anthropic's financial-services repository. Use when Codex needs investment banking, equity research, private equity, wealth management, fund administration, financial operations, KYC/onboarding, market research, DCF, LBO, comparable-company analysis, 3-statement modeling, earnings notes, IC memos, pitch decks, GL reconciliation, NAV tie-out, statement audit, or related financial model/research/deck workflows derived from github.com/anthropics/financial-services. Also use when the user mentions Anthropic financial-services plugins, Claude financial-services slash commands such as /dcf or /comps, or named agents such as Pitch Agent, Market Researcher, GL Reconciler, KYC Screener, Earnings Reviewer, or Model Builder.
---

# Anthropic Financial Services

## Overview

Use this skill as a Codex adapter for the bundled Anthropic financial-services playbooks. The upstream source is included under `references/upstream/`, with Codex-specific routing notes in `references/adapter-notes.md`.

This skill does not make financial, investment, legal, tax, or accounting decisions. Produce analyst work product for human review, preserve source trails, and flag missing support as `[UNSOURCED]`.

## Quick Start

1. Read `references/source-index.md` to pick the smallest relevant upstream skill, command, or agent playbook.
2. Read `references/adapter-notes.md` for Codex translation rules if the task involves slash commands, agents, MCP connectors, Excel, or Office JS.
3. Read only the selected upstream file and any directly referenced companion file.
4. Confirm available data sources before using provider-specific instructions. MCP manifests in `references/upstream/**/.mcp.json` are reference manifests, not proof that a connector is installed.
5. Build editable workspace artifacts and stop at the review checkpoints required by the selected upstream workflow.

## Routing

- End-to-end named workflow: read the matching agent file from `references/source-index.md`, then load the listed skill files.
- Narrow modeling task such as DCF, LBO, comps, 3-statement model, Excel audit, deck QC, or clean data: read the matching vertical skill under `references/upstream/plugins/vertical-plugins/financial-analysis/skills/`.
- Investment banking deliverable such as CIM, teaser, buyer list, merger model, one-pager, process letter, pitch deck, or deal tracker: use the investment-banking vertical skill or command.
- Equity research deliverable such as earnings note, preview, initiation, model update, morning note, sector overview, thesis tracker, catalyst calendar, or idea screen: use the equity-research vertical skill or command.
- Private equity workflow such as deal sourcing, deal screening, diligence prep, IC memo, portfolio monitoring, returns analysis, unit economics, value creation plan, or AI readiness: use the private-equity vertical skill or command.
- Wealth management workflow such as client review, financial plan, proposal, rebalancing, tax-loss harvesting, or client report: use the wealth-management vertical skill or command.
- Fund admin or finance ops workflow such as GL reconciliation, break tracing, accruals, roll-forwards, variance commentary, NAV tie-out, or statement audit: use fund-admin skills and the relevant agent playbook.
- KYC or onboarding task: use operations skills and the KYC screener agent playbook.
- Claude slash command request such as `/comps`, `/dcf`, `/earnings`, or `/ic-memo`: treat the upstream command file as a prompt recipe and execute the equivalent Codex workflow manually.

## Execution Rules

- Cite every hardcoded financial input with its source, date, and relevant reference. If a source is unavailable, mark the value `[UNSOURCED]`.
- Prefer live spreadsheet formulas over pasted calculated values when creating financial models.
- Follow upstream checkpoint instructions. Do not build a full downstream model or deck after an unresolved upstream assumption.
- If an upstream workflow assumes FactSet, Daloopa, S&P Global, LSEG, PitchBook, Morningstar, Aiera, Moody's, Egnyte, Chronograph, MT Newswires, or similar MCP access, first verify that the tool exists in the current session.
- If required connectors are unavailable, ask for user-provided source files or use approved public/current sources with explicit caveats.
- Keep regulated, client, and non-public information out of external tools unless the user has explicitly provided and approved that workflow.

## Reference Files

- `references/source-index.md`: generated catalog of bundled agent, skill, command, and connector references.
- `references/adapter-notes.md`: Codex-specific behavior, limitations, and safety notes.
- `references/mcp-connectors.md`: connector names and upstream endpoint manifests.
- `references/upstream-attribution.md`: source commit and license details.
- `references/upstream/`: bundled upstream repository subset.

To regenerate the reference indexes after refreshing `references/upstream/`, run:

```bash
python3 scripts/build_reference_index.py
```

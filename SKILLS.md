# Skills

repo-signal ships local skills for maintaining static repository analysis,
symbolic intelligence exports, semantic memory, docs, terminal UX and release
readiness.

The table below is generated from SKILL.md frontmatter by
`./scripts/check-skills.sh --fix`. Do not edit it by hand.

`skills/platform-skills.md` maps these local skills to OpenAI Platform skill
IDs; it is not a skill itself.

## Built-in skills

<!-- BEGIN GENERATED SKILLS TABLE -->
| Skill | Description |
| ----- | ----------- |
| [docs-maintainer](skills/docs-maintainer/SKILL.md) | Use when keeping repository documentation consistent after code, CLI, release, workflow, README, wiki, or GitHub Pages changes. Helps update docs surfaces without inventing behavior. |
| [openai-vector-store-refresh](skills/openai-vector-store-refresh/SKILL.md) | Check, refresh, and verify OpenAI vector stores for MQ repos, especially macos-scripts semantic repository memory; use for Codex or Claude sessions that need safe vector-store updates. |
| [release-readiness](skills/release-readiness/SKILL.md) | Use when preparing a repo release, checking tests, docs, versioning, changelog, Git status, and publish readiness. |
| [repo-aware](skills/repo-aware/SKILL.md) | Use when working inside a repo and needing repo-specific context from docs, tooling, tests, git state, repo-signal reports, and local conventions before acting. |
| [repo-product-auditor](skills/repo-product-auditor/SKILL.md) | Review GitHub repositories as products. Use when asked to improve a repo, README, GitHub profile, pinned repo strategy, discovery, case page, product positioning, or launch readiness. |
| [scoring-contract-maintainer](skills/scoring-contract-maintainer/SKILL.md) | Maintain repo-signal scoring rules, weights, thresholds and missing-data semantics. Use for "poängen blev fel", "ändra readiness-gränsen", or scoring changes that affect doctor/report results and downstream consumers; exclude presentation-only edits and symbolic exports. |
| [semantic-memory-maintainer](skills/semantic-memory-maintainer/SKILL.md) | Use when maintaining OpenAI vector stores, semantic repository memory, knowledge packs, indexed markdown, file_search sources, or repo memory freshness across projects. |
| [symbolic-intelligence-exporter](skills/symbolic-intelligence-exporter/SKILL.md) | Use when adding or changing repo-signal symbolic exports such as symbol_index.json, callgraph.json, repo_summary.json, risk_map.json, semantic packs, or schemas consumed by mq-mcp and mq-agent. |
| [terminal-ui-polisher](skills/terminal-ui-polisher/SKILL.md) | Improve terminal, CLI, TUI, ASCII, ANSI, and command-surface interfaces with focus on clarity, hierarchy, keyboard flow, spacing, status feedback, and product-level polish. |
| [verifier-repo-signal](skills/verifier-repo-signal/SKILL.md) | Verify a repo-signal change through the real CLI against an isolated temporary Git repo, inspecting JSON, text, scores or export files and neighbouring failure paths. Use when asked whether inspect, doctor, report or symbolic export changes really work. Not for running test suites, release gates, cloud memory refreshes or whole-stack health checks. |
<!-- END GENERATED SKILLS TABLE -->

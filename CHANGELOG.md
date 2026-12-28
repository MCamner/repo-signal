# Changelog

<!-- markdownlint-disable MD024 -->

## [Unreleased]

### Added

- `verifier-repo-signal`: shared Codex/Claude runtime-verification skill with isolated fixture repos, exact-checkout CLI execution and no fixture memory emission.

### Fixed

- `bin/repo-signal` runs the checkout it belongs to. Before, it always ran `~/repo-signal`, or the checkout in the current directory.

## [1.9.0] - 2026-10-24

### Changed

- `.mq/repo-contract.json` declares `release_mode: pull_request`, which is how
  every release since 1.5.0 has landed. `./release.sh --publish` now refuses
  in that mode instead of pushing main, and points to the PR flow and
  `--publish-wiki`.

### Fixed

- The wiki Command-Reference ends with the repo version instead of a
  wall-clock timestamp. Every run produced a different page, so the release
  check always reported a wiki change and every `--publish-wiki` pushed a
  commit.

### Added

- `doctor --verification` consumes mq-agent's read-only validation of an existing
  HEAD-based changed-file receipt. Additive `doctor.v1.verification` distinguishes
  PASS, FAIL, STALE and NOT_VERIFIED independently of unchanged structural scores.
  Default doctor performs no provider call. Missing, partial, malformed or
  unavailable evidence never passes. Text reports explicitly label static scores.

## [1.8.0] - 2026-10-19

### Fixed

- `repo-signal export PATH` without `--output` now writes the packs into
  `PATH/.repo-signal/exports/`. The CLI passed a cwd-relative default, so
  exporting another repo overwrote the index of whatever checkout the shell
  stood in. An explicit relative `--output` still resolves from the cwd.
- `release.sh --publish` no longer pushes the wiki Command-Reference during the
  check phase, before the summary could block the release and before the tag.
  The check phase only reports a difference; the push follows the tag.

### Added

- `release.sh --publish-wiki`: post-merge step for pull-request releases.
  Requires a clean tree and tag `v<VERSION>` on HEAD, then pushes the wiki
  Command-Reference and fails if it was not updated. Releases land through
  pull requests, and the wiki push lived only in `--publish`, so 1.4.2 through
  1.7.1 shipped without a wiki update (16 of 26 commands published).

- Contract tests for the two records repo-signal produces for mqobsidian:
  `memory-observation.v1` (from `inspect`) and `repo-review.v1` (the committed
  review-export fixture) are validated against the schemas themselves, vendored
  byte-identical in `schemas/vendor/`, instead of only against hand-copied key
  lists. CI checks out mqobsidian and fails on drift between the copies and the
  owner's files. New `test` extra (`pytest`, `jsonschema`) for the suite.

## [1.7.1] - 2026-09-15

### Fixed

- `TestMqAgentIntegration` asserted that an empty `OPENAI_VECTOR_STORE_ID`
  makes mq-agent report `missing-vector-store`. mq-agent changed that on
  2026-09-12: an empty or whitespace-only value now means its canonical store,
  and the status line names where the id came from. The assertion described a
  contract that no longer existed, and it blocked `release-check.sh` on main.
  Both halves are now asserted — absence resolves to the canonical store, and
  an explicit id still wins — against the source label rather than the
  canonical id, which is mq-agent's constant and not this repo's to repeat.

  It went stale unnoticed for three months because the class is skipped unless
  `mq-agent` is on `PATH`, and no workflow installs it. The tests only ever run
  on a developer machine.

## [1.7.0] - 2026-09-11

### Added

- Added the `openai-vector-store-refresh` skill for safe preview, refresh, and
  verification of MQ OpenAI vector stores. Credentials must come from the
  process environment or the supported project configuration — the skill never
  starts a login shell or sources a dotfile to find one — and commands name the
  target repository through `REPO_PATH` rather than a hard-coded checkout path.

### Fixed

- A repository scan described the machine as much as the repository. It walked
  the filesystem and filtered through a hand-maintained `IGNORE_DIRS` denylist
  that could not keep up — this checkout carries 259 tracked files against 2,604
  gitignored ones, and `.repo-signal/`, `.cursor/` and `.codegraph/` were all
  missing from the list. The scan now asks git what belongs to the repository:
  tracked files plus untracked files that are not ignored, so work in progress
  still counts while local tool directories do not. Outside a git repo nothing
  changes.
- Two committed examples published gitignored paths.
  `examples/inspect/inspect.txt` listed `.repo-signal (9)` among its top
  directories, and `examples/exports/symbol_index.json` carried
  `.repo-signal/chroma/chroma.sqlite3` nine times. Both are regenerated, and
  `tests/test_scanner_hermeticity.py` now holds every generated example to the
  invariant, asking git for the ignored set rather than hard-coding it.
- `repoaware` had two more filesystem walks with their own denylists, found
  while auditing the generators. `ranking.py` leaked `.cursor/mcp.json` into
  `examples/repoaware/review.md`, and `context_builder.py` built its repo tree
  from `find`, whose order is not stable across filesystems. Both now use the
  same git-visible set, which makes the tree deterministic as well.

- `publish-checklist` no longer treats an empty `docs/screenshots/` directory as
  a screenshot gallery; at least one image is required. The check tested only
  that the path existed, so `mkdir docs/screenshots` scored the point while the
  gallery stayed empty — and the fix plan handed the user exactly that command.
  A path that is a file, or a folder holding only a placeholder README, does not
  pass either, and both fix-plan hints now ask for a real screenshot.
- `repo-signal inspect` labelled `docs/screenshots` "Screenshots/output
  gallery" in its human output, which read as a claim about content. Beside the
  checklist warning above, an empty folder printed `[OK] Screenshots/output
  gallery` next to a request for an image and the two lines looked like a
  contradiction. The text now says "Screenshots/output directory". This is a
  rendering change only: `core_files` is a presence inventory, and the
  `inspect.v1` payload — its label, its `exists` predicate and its issue
  strings — is byte-identical.

### Changed

- Version surfaces moved to 1.7.0: `VERSION`, `pyproject.toml`,
  `repo_signal.__version__` and `.mq/repo-contract.json`.

## [1.6.0] - 2026-09-11

### Added

- `docs/MQOBSIDIAN_BOUNDARY.md` states who owns what across the repo-signal →
  mqobsidian boundary — repo-signal produces signals, mqobsidian stores them,
  mq-agent owns scoring and promotion — and documents the failure behavior of
  both export paths. `review-export` reports and exits 2; observation emission
  stays silent, because a broken vault must not change what `inspect` returns.
- `tests/test_mqobsidian_boundary.py` proves both export paths end to end
  against a temporary vault, including that a run creates only the expected
  file and leaves pre-existing notes byte-identical. The fixture redirects
  `HOME` as well as `MQ_OBSIDIAN_DIR`, so a test that forgot the environment
  variable cannot fall through to `~/mqobsidian` and append to a real vault.
- `examples/integrations/mqobsidian_export.sh` exports one review into the
  vault named by `MQ_OBSIDIAN_DIR`, with no user-specific absolute path, and
  refuses to run rather than falling back to a developer's real notes.
- A `renamed-checkout` CI job runs the full suite from a checkout directory
  that is not named `repo-signal`, so the acceptance criterion is enforced
  instead of remembered.

### Fixed

- `repo-signal review-export` printed a Python traceback when the vault was not
  writable. The handler caught `FileExistsError` and `FileNotFoundError` but
  not `PermissionError`, so the one failure most likely to involve someone
  else's vault was the one that dumped a stack trace. Every I/O fault now
  reports a single readable line and exits 2.
- Three tests asserted the literal string `repo-signal` against output that
  carries the checkout directory's name, so the suite passed only in a
  directory that happened to be called that and failed in a `git worktree`.
  The expectations are now derived from the path each test passes in. Same
  class as the shell-discovery defect: the test read implicit machine context
  instead of its own input.

### Changed

- Version surfaces moved to 1.6.0: `VERSION`, `pyproject.toml`,
  `repo_signal.__version__` and `.mq/repo-contract.json`. v1.5.0 was tagged on
  its own release-closure commit rather than on a later `main`, so the v1.6.0
  work above never sat under a tag whose metadata said 1.5.0.

## [1.5.0] - 2026-09-11

### Added

- `repo_signal/redaction.py` makes "no machine-local paths in exported
  artifacts" a contract invariant rather than a convention. It is a shape rule
  over POSIX absolute paths, Windows drive paths, UNC shares and `~` expansions,
  so the same defect cannot return in another platform's syntax.
- `docs/MEMORY_OBSERVATION_SCHEMA.md` documents the `memory-observation.v1`
  producer fields, the opt-in gate, the failure-isolation guarantee, and the
  ownership boundary: repo-signal produces signals, mqobsidian stores them,
  mq-agent owns scoring and promotion. An observation is a proposal, not a
  memory.
- `tests/test_memory_emit.py` and `tests/test_redaction.py` cover observation
  schema, no-issue behavior, opt-in gating, write-failure isolation, and the
  path invariant.
- `examples/review-export/repo-review.v1.md` is a public-safe fixture of the
  review export contract, rendered from fixed synthetic input by
  `scripts/generate-review-fixture.py`. `--check` detects drift, and
  `release.sh` runs it.
- `release.sh` gained an `mqobsidian export contracts` section covering both
  export paths: the fixture is current, declares `schema: repo-review.v1`,
  preserves `source_schema: inspect.v1`, and neither exporter emits a
  machine-local path.

- `repo_signal/commands.py` is now the single declaration of the command
  surface. Top-level `--help` and the unknown-command fallback list are
  generated from it, and `tests/test_command_registry.py` holds the dispatch
  chain in `cli.main()`, `docs/COMMANDS.md`, and the README examples to the same
  list, so a command can no longer be added in one place and forgotten in
  another.
- `docs/COMMANDS.md` gained the five sections it was missing: `brief`, `export`,
  `readiness`, `readme`, and `scan`.

### Fixed

- `memory-observation.v1` embedded an absolute machine-local path in
  `evidence.reference` — the emitting machine's checkout location, such as
  `/Users/<name>/repo-signal`. A reference identifies the evidence, not the
  machine it was produced on: a path inside the repository is now rewritten
  repository-relative, and the repository root becomes the repository name. The
  observation surface is local-only and gitignored, so nothing had left the
  machine, but the records were machine-specific and worse to move or compare.

- `brief`, `readiness`, and `portfolio` dispatched but were absent from
  `repo-signal --help`; `portfolio` was missing from the unknown-command
  fallback list as well. Four hand-maintained views of the command surface had
  drifted apart and each gave a different answer.
- `<command> --help` fell through to the option parsers. `brief --help`,
  `readiness --help`, and `portfolio check --help` printed `Unknown option` and
  exited 2. `wiki --help` treated `--help` as a repository path and printed a
  wiki report for a repo of that name. Every command now prints usage and exits
  0; `wiki export --help` keeps its detailed screen.

- `wiki export` wrote the same eight pages for every target repository. The
  content described repo-signal itself, so following `docs/PUBLISH-FLOW.md` for
  any other repo published false claims about that project. Pages are now built
  from the target repo's own files — `README.md`, `VERSION`, `CHANGELOG.md`,
  `ROADMAP.md`, `docs/architecture.md`, `docs/COMMANDS.md`, `skills/` — and a
  page whose source is missing states that instead of inventing content.
- `wiki export` now reads only files git tracks. Repos keep local-only material
  in ordinary directories, and reading off the filesystem alone leaked
  gitignored filenames into pages meant for a public wiki.
- `repo-signal wiki export --help` printed `Unknown wiki export option: --help`
  and exited 2, leaving `--output` undiscoverable from the CLI.

- `tools/generate_wiki_command_ref.py` imported `cli.HELP_TEXT` and regex-parsed
  the rendered help screen. The command registry replaced that constant, so the
  import failed and the wiki Command-Reference silently stopped being generated
  — `release.sh` reports it only as a skipped step, so the release check stayed
  green. It now reads `repo_signal/commands.py` directly, which also fixes rows
  dropped for commands whose name wraps onto its own line in the help output.

### Changed

- `pyproject.toml` now declares the Python 3.12 classifier. `requires-python`
  was already `>=3.11` and CI has been running the full suite on 3.11 and 3.12,
  so the published metadata under-claimed the tested matrix. Verified for this
  release on 3.11, 3.12 and 3.14: `331 passed, 219 subtests`.

## [1.4.2] - 2026-07-18

### Fixed

- Fix-forward from known-bad `v1.4.1`, whose repo contract remained at `1.4.0`.
- Added release checks that keep `.mq/repo-contract.json` aligned with all other
  version surfaces and expose a machine-readable stack preflight verdict.
- Made release checks honor `PYTHON_BIN` so every step uses the supported,
  operator-selected Python interpreter.
- Create annotated release tags with an explicit message, including when the
  operator's Git configuration requires signed tags.

### Changed

- Added a root `release-check.sh` conforming to the `repo_release_check.v1`
  contract: `--json` emits the machine-readable verdict (`schema`, `repo`,
  `status`, `blockers`, `warnings`, `evidence`) on clean stdout and exits 0;
  human mode prints per-check ok/FAIL. Runs the read-only checks (contract/
  CHANGELOG/README version surfaces, `check-docs-consistency.sh`, pytest). Lets
  mq-agent's `stack release --all --preflight` read the release verdict.

## [1.4.0] - 2026-06-08

### Added

- `repo-signal readiness [path] [--format text|markdown|json]` — release/readiness
  export combining version alignment, metadata freshness, publish-checklist quality,
  and a deterministic release_gate block into a single JSON contract.
- `readiness.v1` JSON schema: `schema`, `repo`, `path`, `generated_at`,
  `version` (current/aligned/sources), `metadata` (changelog_has_current,
  readme_has_version, roadmap_next_target), `quality` (publish_checklist_score,
  publish_checklist_pass, test_file_count), `release_gate` (ready/blocked/blockers).
- 25 tests in `tests/test_readiness.py` covering schema shape, version alignment,
  metadata freshness, release gate logic, output formats, and edge cases.
- `docs/READINESS_SCHEMA.md` — full field reference and mq-agent/mq-mcp
  integration pattern.
- `examples/readiness/` — generated `readiness.v1.json`, `readiness.txt`,
  `readiness.md`.

## [1.3.0] - 2026-06-03

### Added

- `repo-signal brief [path] [--format text|markdown|json]` — compact daily
  health summary combining publish checklist score, risk map, and suggestions
  into a single fast scan. No API keys required.
- `brief.v1` JSON schema: `schema`, `repo`, `path`, `generated_at`,
  `last_commit`, `health` (score/total/label),
  `risks` (high/medium/low/total/top), `suggestions` (total/by_risk/top).
- `repo_signal/brief.py` — `build_brief()` and `format_brief()` with text,
  markdown, and JSON output formats.
- 19 tests in `tests/test_brief.py` covering schema, health labels, all three
  output formats, risk count consistency, and top-list bounds.
- `examples/integrations/mq_agent_consumer.py` now prefers the current Python
  environment's `repo_signal` module before falling back to a `repo-signal`
  binary on `PATH`, avoiding stale global CLI versions during local tests.

## [1.2.0] - 2026-06-03

### Added

- `tests/test_mq_mcp_integration.py` — 15 tests proving repo-signal export
  packs match mq-mcp consumer field expectations end-to-end. Covers
  callgraph edge fields (`source`, `target`), symbol fields (`name`,
  `file_path`), repo_summary schema check, risk_map list contract, and
  graceful degradation when `.repo-signal/exports/` is absent.
- `examples/integrations/mq_mcp_pack_merge.sh` — runnable smoke script that
  generates all four packs and verifies schema fields against mq-mcp consumer
  expectations. Exit 0 on pass, exit 1 on any failure.
- `docs/MQ_MCP_INTEGRATION.md` — step-by-step integration guide covering the
  full `repo-signal export` → `.repo-signal/exports/` → mq-mcp merge flow,
  schema field contract per pack, graceful degradation behaviour, and CI usage.

## [1.1.0] - 2026-05-28

### Added

- `repo-signal export` command — generates four symbolic intelligence packs to
  `.repo-signal/exports/` (or caller-specified `--output DIR`).
- `symbol_index.v1` — public symbols, file inventory, ownership hints.
  Covers Python classes/functions and shell functions.
- `callgraph.v1` — import/source dependency graph with edges, hub files
  (imported by ≥ 3 files), and per-file imports/importers maps.
- `repo_summary.v1` — compact repository context (version, description,
  languages, key files, stable contracts, top symbols) for AI consumer injection.
- `risk_map.v1` — structural risk signals (large files, missing docs,
  no tests, high fan-in) with level and kind fields. No AI findings.
- `repo_signal/exports/` package: `symbol_index.py`, `callgraph.py`,
  `repo_summary.py`, `risk_map.py`.
- `repo_signal/export_packs.py` — orchestrator; selective export via
  `--symbol-index`, `--callgraph`, `--repo-summary`, `--risk-map`, `--all`.
- `docs/EXPORT_SCHEMAS.md` — full field reference for all four schemas
  and mq-mcp integration pattern.
- `examples/exports/` — generated output for all four schema contracts.
- 31 new tests in `tests/test_exports.py` covering schema validation,
  field contracts, selective export, CLI smoke tests.

## [1.0.0] - 2026-05-26

### Changed

- Promoted package metadata to `1.0.0` and `Development Status :: 5 - Production/Stable`
- Locked the documented stable CLI surface for v1.x: `analyze`, `inspect`, `doctor`, `publish-checklist`, `report`, `suggest`, `repoaware`, and `demo`
- Updated README and ROADMAP to mark v1.0.0 stability gates complete

### Added

- `release.sh` now validates all four stable JSON contracts: `inspect.v1`, `doctor.v1`, `report.v1`, `suggest.v1`
- `docs/INTEGRATIONS.md` now documents safe consumption for all four stable JSON contracts

### Verified

- `repo-signal --version` returns `repo-signal 1.0.0`
- `repo-signal --help` includes all stable commands
- Full test suite passes: 155 passed, 2 skipped
- `repo-signal publish-checklist . --fail-under 16` passes

## [0.7.1] - 2026-05-25

### Added

- `docs/REPORT_SCHEMA.md` — full field reference for `report.v1` JSON contract
- `docs/SUGGEST_SCHEMA.md` — full field reference for `suggest.v1`, no-mutation guarantee documented
- `docs/COMMANDS.md` — added `repo-signal report` and `repo-signal suggest` command entries
- `examples/report/` — generated `report.v1.json`, `report.txt`, `report.md`
- `examples/suggest/` — generated `suggest.v1.json`, `suggest.txt`, `suggest.md`
- `release.sh` — `report.v1` and `suggest.v1` schema checks added

### Changed

- Bumped VERSION, `pyproject.toml` and `repo_signal/__init__.py` to 0.7.1
- ROADMAP: v0.7.1 marked done, v0.6.0 title cleaned up ("dashboard artifacts" → "unified report and export")

### Verified

- 157 tests pass
- `repo-signal report .` — text, markdown and JSON output verified
- `repo-signal suggest .` — text, markdown and JSON output verified
- `release.sh` — report.v1 and suggest.v1 schema checks pass

## [0.7.0] - 2026-05-24

### Added

- `repo-signal suggest [path] [--format text|markdown|json]` — safe patch suggestions, no mutations
- `suggest.v1` JSON schema for machine-readable suggestion output
- `repo_signal/suggest.py` — `build_suggestions`, `format_suggestions`
- `tests/test_suggest.py` — 23 tests including explicit no-mutation guarantees
- `repo_suggest` tool registered in mq-agent TOOL_REGISTRY
- `tasks/suggest.yaml` — mqlaunch task using 8 tools: `repo_scan`, `repo_publish_checklist`, `repo_readme_score`, `git_status`, `git_log`, `repo_signal_json`, `repo_suggest`

### Changed

- Bumped VERSION, `pyproject.toml` and `repo_signal/__init__.py` to 0.7.0
- ROADMAP: v0.7.0 marked done, v1.0.0 next

### Verified

- 157 tests pass
- `repo-signal suggest .` — text, markdown och JSON output verified
- `mq-agent task run suggest-patches` — all 8 steps pass
- No files created or modified during suggest run

## [0.6.0] - 2026-05-24

### Added

- `repo-signal report [path] [--format text|markdown|json]` — unified report combining inspect and publish-checklist
- `report.v1` JSON schema for machine-readable output
- `repo_signal/report.py` — `build_report`, `format_report`
- `tests/test_report.py` — 17 tests

### Changed

- Bumped VERSION, `pyproject.toml` and `repo_signal/__init__.py` to 0.6.0
- ROADMAP: v0.6.0 marked done, v0.7.0 next
- ROADMAP headers: corrected v0.2.0/v0.4.0/v0.5.0 to `## Completed:`

### Verified

- 134 tests pass
- `scripts/check-docs-consistency.sh` passes
- `repo-signal report .` verified text, markdown and JSON output

## [0.5.0] - 2026-05-24

### Added

- `tests/test_semantic_upload.py` — 12 tests covering dry-run, missing env, exit codes, no-secret guarantee and mq-agent integration
- `docs/SEMANTIC_MEMORY.md` — rewritten with verified dry-run output, safety rules table, no-secret guarantee, mq-agent integration and failure states

### Changed

- Bumped VERSION, `pyproject.toml` and `repo_signal/__init__.py` to 0.5.0
- ROADMAP: v0.5.0 marked done, v0.6.0 next

### Verified

- 117 tests pass
- `scripts/check-docs-consistency.sh` passes
- `repo-signal semantic-upload --dry-run` verified output documented
- `mq-agent memory status` and `mq-agent memory build` verified against this repo

## [0.4.0] - 2026-05-24

### Added

- `docs/MQ_ECOSYSTEM.md` — ecosystem overview, architecture diagram, troubleshooting and CI gate examples
- `examples/integrations/inspect_safe.sh` — safe shell consumer for `inspect.v1`
- `examples/integrations/readiness_gate.sh` — CI publish-readiness gate script
- `examples/integrations/mq_agent_consumer.py` — Python consumer pattern for `inspect.v1` and `doctor.v1`
- `tests/test_mq_ecosystem.py` — 10 integration smoke tests

### Changed

- Bumped VERSION, `pyproject.toml` and `repo_signal/__init__.py` to 0.4.0
- ROADMAP: v0.4.0 marked done, v0.5.0 next

### Verified

- 105 tests pass
- `scripts/check-docs-consistency.sh` passes
- Integration examples run against this repo

## [0.3.0] - 2026-05-24

### Added

- `tests/test_contracts.py` — 14 schema contract tests for `inspect.v1` and `doctor.v1`
- `schema: "doctor.v1"` field added to `doctor --json` output (alongside legacy `schema_version`)
- `docs/INTEGRATIONS.md` — mq-agent integration example added
- `docs/DOCTOR_SCHEMA.md` — updated to document `schema` field and safe consumption pattern

### Changed

- Bumped VERSION, `pyproject.toml` and `repo_signal/__init__.py` to 0.3.0
- ROADMAP: v0.3.0 marked as current, v0.4.0 as next

### Verified

- 95 tests pass
- `scripts/check-docs-consistency.sh` passes
- `scripts/check-packaging.sh` passes
- `repo-signal inspect --json .` returns `schema: inspect.v1`
- `repo-signal doctor --json .` returns `schema: doctor.v1`

## [0.2.1] - 2026-05-24

### Added

- `scripts/check-docs-consistency.sh` — version sync, CHANGELOG and readability guards
- `## v0.2.1 status` proof section in README
- `.markdownlint.json` with `siblings_only: true` to suppress expected duplicate heading warnings

### Changed

- Bumped VERSION, `pyproject.toml` and `repo_signal/__init__.py` to 0.2.1
- Updated ROADMAP: v0.2.0 fully done, v0.2.1 as current next step

### Verified

- 81 tests pass
- `scripts/check-docs-consistency.sh` passes
- `scripts/check-packaging.sh` passes
- `repo-signal publish-checklist . --fail-under 16` passes

## [0.2.0] - 2026-05-22

### Added

- Added `docs/PYPI.md` with PyPI Trusted Publisher values and install verification guidance.
- Added `scripts/check-pypi-readiness.sh` to run all checks before real PyPI publish.
- Added manual PyPI publish workflow (`.github/workflows/pypi.yml`).

### Changed

- Updated README install section to show `pipx install repo-signal` as v0.2.0 target.
- Updated roadmap to v0.2.0 stable install story focus.

### Verified

- `scripts/check-pypi-readiness.sh` passes.
- TestPyPI install verified — wheel, CLI, and `inspect.v1` all confirmed.
- 78 tests pass.
- `repo-signal publish-checklist . --fail-under 16` passes 16/16.

## [0.1.21] - 2026-05-22

### Added

- Added `docs/TRUSTED_PUBLISHING.md` with TestPyPI Trusted Publisher setup values.
- Added `scripts/check-trusted-publishing-setup.sh` to verify workflow and docs are correctly configured.
- Added `docs/TESTPYPI.md` with safe TestPyPI dry-run guidance.
- Added `scripts/check-testpypi-readiness.sh` to verify build artifacts with `twine check`.
- Added manual TestPyPI GitHub Actions workflow.
- Added TestPyPI and Trusted Publishing documentation links from README.

### Changed

- Updated TestPyPI workflow to run Trusted Publishing setup check in readiness job.
- Updated roadmap and release checklist with Trusted Publishing verification steps.

### Verified

- `scripts/check-trusted-publishing-setup.sh` passes.
- `scripts/check-testpypi-readiness.sh` passes — twine check PASSED for wheel and sdist.
- `scripts/check-packaging.sh` passes.
- `scripts/check-generated-examples.sh` passes.
- 78 tests pass.
- `repo-signal publish-checklist . --fail-under 16` passes 16/16.
- Tests, Packaging, Publish Checklist, Generated examples CI — all green.

## [0.1.19] - 2026-05-22

### Added

- Added `docs/PACKAGING.md` with PyPI / pipx readiness guidance.
- Added `scripts/check-packaging.sh` for local wheel-build and clean install smoke tests.
- Added packaging CI workflow.

### Changed

- Updated README install section to separate local development install from future pipx target.
- Updated roadmap release readiness checklist with packaging checks.

### Verified

- `scripts/check-packaging.sh` passes.
- `scripts/check-generated-examples.sh` passes.
- 78 tests pass.
- `repo-signal publish-checklist . --fail-under 16` passes 16/16.
- Packaging CI, Tests, Publish Checklist, Generated examples — all green.

## [0.1.18] - 2026-05-21

### Changed

- Rewrote `release.sh` as a full release workflow tool with structured checks and `--publish` flag.
- `release.sh` now verifies: version sync, CHANGELOG entry, clean git tree, tests, generated examples, `inspect --json` schema, publish-checklist score, README score, and wiki state.
- `release.sh --publish` tags, pushes, and creates a GitHub release with notes pulled from CHANGELOG.
- Dry run (`./release.sh`) blocks on failures and shows a summary table.

### Verified

- 78 tests pass.
- `scripts/check-generated-examples.sh` passes.
- `repo-signal publish-checklist . --fail-under 16` passes 16/16.
- `./release.sh` runs clean and shows all checks.

## [0.1.17] - 2026-05-21

### Added

- Added `scripts/check-generated-examples.sh` for generated example verification.
- Added `scripts/generate-examples.sh` for refreshing canonical examples.
- Added generated examples CI workflow (`.github/workflows/examples.yml`).
- Added `docs/GENERATED_EXAMPLES.md`.

### Changed

- Updated README and roadmap with generated example verification guidance.
- Strengthened release readiness workflow with example check step.

### Verified

- 78 tests pass.
- `scripts/check-generated-examples.sh` passes.
- `repo-signal publish-checklist . --fail-under 16` passes 16/16.
- Generated examples CI workflow is green.

## [0.1.16] - 2026-05-21

### Added

- Added root-level `ROADMAP.md` for clearer project direction and release readiness.
- Added roadmap links from README and GitHub Pages docs.
- Added `docs/INTEGRATIONS.md` — integration guide for mqlaunch, mq-mcp, mq-hal, and Bridget consuming `inspect.v1`.
- Added `inspect --json` to README quick-start and command surface.

### Changed

- Clarified release checklist, version milestones, and integration contract expectations in roadmap.
- Documented `inspect --json` and `inspect.v1` integration contract more prominently in `docs/COMMAND_SURFACE.md` and `docs/index.html`.

### Verified

- 78 tests pass.
- `repo-signal inspect --json` returns `schema: inspect.v1`.
- `repo-signal publish-checklist . --fail-under 16` passes with 16/16.
- `repo-signal doctor` reports 100/100 across all categories.
- GitHub Actions green after push.

## [0.1.15] - 2026-05-21

### Added

- `repo-signal inspect --json` and `repo-signal inspect --format json`.
- `inspect.v1` JSON integration contract for mqlaunch, mq-hal, mq-mcp, Bridget, CI helpers, and dashboards.
- `docs/INSPECT_SCHEMA.md`.
- `inspect.v1.json` generated as part of `repo-signal demo --generate`.

### Changed

- Updated command reference (`docs/COMMANDS.md`) to document the inspect JSON contract.

## [0.1.14] - 2026-05-21

### Changed

- Massive README split and documentation refactor for better discoverability.
- Modularized documentation moved to `docs/`: `REPOAWARE.md`, `SEMANTIC_MEMORY.md`, `PUBLISH_CHECKLIST.md`, `README_STRUCTURE.md`, and `COMMAND_SURFACE.md`.
- Streamlined `README.md` to focus on pitch, installation, and quick-start, linking to deeper docs.
- Updated "Planned features" in README with clear "Not started" vs "Partially implemented" status.

### Verified

- 75 tests pass.
- All new documentation links are verified.
- README score remains high with clearer structure.

## [0.1.13] - 2026-05-21

### Added

- `repo-signal inspect [path]` for fast repository status, detected signals, likely issues, and recommended next commit.
- Inspect output examples under `examples/inspect/` and `examples/demo/`.

### Changed

- Added `inspect` to CLI help, command reference, README command surface, roadmap, and tests.
- `repo-signal demo --generate` now includes `inspect.txt`.

### Verified

- 75 tests pass locally.
- `repo-signal inspect .` reports public readiness, detected signals, core files, possible issues, and recommended next commit.
- Smoke-tested `inspect` against `repo-signal`, `macos-scripts`, `mq-mcp`, and `coolThing`.
- GitHub Actions Tests, Publish Checklist, and Pages deployment are green for the inspect commit.

## [0.1.12] - 2026-05-21

### Added

- `repo-signal demo --generate` for creating local demo reports.
- Generated demo reports under `examples/demo/`.
- Golden output examples for doctor, analyze, and RepoAware workflows.
- Screenshot/output gallery documentation.
- Command reference and doctor schema links from README.

### Changed

- Improved README onboarding and public-facing positioning.
- Replaced "Early MVP" status with "Early but usable CLI tool".
- Split available commands from future command ideas.
- Refreshed doctor and analyze examples after demo generation.

### Verified

- 74 tests pass.
- `repo-signal doctor` reports 100/100 across repo health, release maturity, docs quality, and AI readiness.
- `repo-signal publish-checklist . --fail-under 16` passes with 16/16.
- GitHub Actions Tests, Publish Checklist, and Pages deployment are green.

## [0.1.11] - 2026-05-20

### Added

- `doctor --json` / `--format json` — machine-readable doctor output (schema version `doctor.v1`).
- `doctor --json` short flag as alias for `--format json`.
- `docs/DOCTOR_JSON.md` — JSON output documentation and schema reference.

### Changed

- `doctor_repo()` refactored into `build_doctor_result()` + `format_doctor_report_from_result()` for clean JSON/markdown separation.
- All previous callers of `format_doctor_report()` remain compatible via thin wrapper.

### Verified

- 71 tests pass on Python 3.11 and 3.12.
- `repo-signal doctor --json` produces valid `doctor.v1` JSON.
- `repo-signal doctor --format json` and `--json` short flag both work.
- `repo-signal doctor --format xml` exits with code 2.
- mq-hal `doctor_commands()` falls back to `repo-signal doctor --json` automatically.

## [0.1.10] - 2026-05-15

### Fixed

- `repo-signal semantic-upload --dry-run` now works fully offline without `OPENAI_VECTOR_STORE_ID`.
- Dry-run output shows `(not set)` for vector store when no target is configured.
- Real upload still requires `OPENAI_VECTOR_STORE_ID` or `--vector-store-id`.

### Added

- `semantic-upload` documented in README with full generation flow and command variants.
- `semantic-upload` added to the command surface tree.
- Install section added to README with copy-paste clone and setup instructions.
- Regression test: `test_openai_upload_dry_run_works_without_vector_store_id`.

### Changed

- CI switched from `python -m unittest discover` to `pytest` to support both unittest and pytest-style tests.

### Verified

- `repo-signal semantic-upload --dry-run` works without any env vars set.
- `repo-signal semantic-upload` fails clearly when `OPENAI_VECTOR_STORE_ID` is missing.
- 68 tests pass on Python 3.11 and 3.12.
- Publish checklist scores 16/16.

## [0.1.9] - 2026-05-12

### Added

- Added `repo-signal portfolio check`.
- Added portfolio-level publish-readiness checks across multiple local repositories.
- Added support for text, Markdown, and JSON portfolio reports.
- Added `repo-signal.yml` portfolio configuration.
- Added portfolio check tests and example reports.

### Changed

- Documented portfolio quality workflow in README.

### Verified

- `repo-signal portfolio check` works.
- `repo-signal portfolio check --format markdown` works.
- `repo-signal portfolio check --format json` works.
- Test suite passes.
- Publish checklist passes.

### Scope

This release turns repo-signal from a single-repo checker into a local portfolio quality tool.

All notable changes to this project will be documented in this file.

## [0.1.8] - 2026-05-12

### Added

- Added `repo-signal actions init`.
- Added GitHub Actions workflow generation for publish-checklist quality gates.
- Added `--fail-under` configuration for generated workflows.
- Added overwrite protection with `--force`.
- Added tests for workflow creation, overwrite protection, and forced overwrite behavior.

### Changed

- Documented GitHub Actions quality gate usage in README.
- Highlighted the CI quality gate workflow on GitHub Pages.

### Verified

- `repo-signal actions init . --fail-under 14` creates `.github/workflows/publish-checklist.yml`.
- Generated workflow runs `repo-signal publish-checklist . --fail-under 14`.
- Test suite passes.
- Publish checklist passes.

### Scope

This release makes repo-signal usable as a reusable GitHub Actions quality gate
initializer for other repositories.

---

## [0.1.7] - 2026-05-12

### Added

- Added `--fail-under` support for `repo-signal publish-checklist`.
- Added CI-friendly threshold behavior for publish-readiness scores.
- Added support for fail-under checks across text, Markdown, and JSON output modes.
- Added tests for pass and fail threshold behavior.

### Changed

- Documented `--fail-under` usage in README and roadmap.

### Verified

- `repo-signal publish-checklist . --fail-under 16` exits with `0`.
- `repo-signal publish-checklist . --fail-under 17` exits with non-zero.
- JSON output works with fail-under thresholds.
- Test suite passes.

### Scope

This release makes `publish-checklist` usable as an automated quality gate for
CI and GitHub Actions.

---

## [0.1.6] - 2026-05-12

### Added

- Added `repo-signal wiki export . --output docs/wiki-export`.
- Added generated wiki export pages for review before publishing.
- Added wiki generator documentation and spec.
- Added tests and validation flow for the wiki export workflow.

### Changed

- Marked Phase 3 - Wiki Generator as mostly done.
- Improved README command rendering and wiki workflow documentation.

### Verified

- `repo-signal wiki plan .` works.
- `repo-signal wiki export . --output docs/wiki-export` works.
- `python3 -m pytest -q` passes.
- `repo-signal publish-checklist .` passes.
- GitHub Pages deployment is successful.

### Scope

This release makes the wiki generator workflow usable and reviewable without
pushing directly to GitHub Wiki.

---

## [0.1.5] - 2026-05-11

### Added

- Added `--format text`, `--format markdown`, and `--format json` for
  `repo-signal publish-checklist`.
- Added structured checklist data for CI, GitHub Actions, reports, and
  automated audit workflows.
- Added tests for JSON output, Markdown output, and invalid format handling.

### Changed

- Updated README and roadmap to document publish checklist output formats.

### Scope

This is a feature release for making `publish-checklist` machine-readable and
report-friendly.

---

## [0.1.4] - 2026-05-11

### Changed

- docs: add changelog section for 0.1.3
- docs: fix design-prototyp checklist example
- docs: add publish checklist examples
- docs: polish README command examples
- update documentation
- docs: add platform skills map
- update project files
- docs: add roadmap issue templates and screenshots folder
- feat: add publish checklist command
- add: wiki Command-Reference generator and auto-update on release check
- update project files
- update project files
- update project files
- update project files
- update documentation
- docs: add changelog section for 0.1.3

---

## [0.1.3] - 2026-05-11

### Changed

- docs: fix design-prototyp checklist example
- docs: add publish checklist examples
- docs: polish README command examples
- update documentation
- docs: add platform skills map
- update project files
- docs: add roadmap issue templates and screenshots folder
- feat: add publish checklist command
- add: wiki Command-Reference generator and auto-update on release check
- update project files
- update project files
- update project files
- update project files
- update documentation
- docs: add changelog section for 0.1.3

---

## [0.1.2] - 2026-05-10

### Added

- Added `repo-signal doctor` for repo health, release maturity, docs quality,
  AI readiness, suggested skills, and RepoAware priority context.
- Added repo-local skill creation with `repo-signal skill new <name>` and
  export support through `repo-signal export-codex`.
- Added `repo-aware` and `release-readiness` skills for repo-first reasoning
  and release validation workflows.
- Added `tools/skill_router.py` for keyword-based skill routing experiments.
- Added semantic, RepoAware, symbol extraction, graph, vector-store, and AI ask
  pipeline modules.
- Added `release.sh` as a safe release-check wrapper that runs status, tests,
  doctor, and README scoring without publishing.

### Changed

- Expanded README and GitHub Pages docs to reflect doctor, skill creation,
  RepoAware, semantic search, and Codex export workflows.
- Expanded CLI help and test coverage for the current command surface.

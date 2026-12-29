# repo-signal Roadmap

repo-signal is an AI-native repository intelligence CLI.

It turns local repository state into clear analysis reports, publish-readiness
signals, JSON integration contracts and high-signal AI context exports.

The goal is simple:

```text
local repo
  ↓
repo-signal
  ↓
human report + JSON contract + AI context
  ↓
better release decisions
```

repo-signal should become the dependable repo-status engine for:

- developers cleaning up old prototypes
- portfolio projects
- release readiness checks
- AI-assisted repository reviews
- local assistant workflows
- mqlaunch command surfaces
- mq-agent semantic memory
- mq-mcp tool workflows
- mq-hal briefs

---

## Current project state

Current version: **v1.9.0**. See [CHANGELOG.md](CHANGELOG.md) for release details.

Unreleased on `main`: shared runtime-verification skill and a launcher fix that
runs the checkout owning `bin/repo-signal`. No next release version is assigned.

Current highest-priority gate:

```text
VERSION, pyproject.toml, README, CHANGELOG and GitHub release state must stay aligned.
```

Current core command surface:

```text
repo-signal
├── analyze
├── inspect
├── inspect --json
├── doctor
├── publish-checklist
├── report
├── suggest
├── repoaware
└── demo
```

Additional documented commands include `positioning`, `semantic-upload`,
`ask`, `readme`, `roadmap`, `wiki`, `hygiene`, `actions init` and `skill new`.

Current stable contracts:

```text
inspect.v1
doctor.v1
report.v1
suggest.v1
```

Current strategic direction:

```text
repo-signal should remain small, scriptable and contract-driven.
```

---

## Release map

| Version | Theme                                                | Status               |
| ------- | ---------------------------------------------------- | -------------------- |
| v0.1.x  | Useful local repo intelligence CLI                   | Done                 |
| v0.1.19 | PyPI / pipx readiness plan                           | Done                 |
| v0.2.0  | Stable install story                                 | Done                 |
| v0.2.1  | Version sync, source readability and release hygiene | Done                 |
| v0.3.0  | Stable repo intelligence contracts                   | Done                 |
| v0.4.0  | mq ecosystem integration                             | Done                 |
| v0.5.0  | Semantic repository memory hardening                 | Done                 |
| v0.6.0  | Unified report and export                            | Done                 |
| v0.7.0  | Safe patch suggestion planning                       | Done                 |
| v0.7.1  | Contract proof and docs completeness                 | Done                 |
| v1.0.0  | Stable repo intelligence platform                    | Done                 |
| v1.1.0  | Symbolic intelligence exports                        | Done                 |
| v1.2.0  | mq-mcp pack merge integration                        | Done                 |
| v1.3.0  | repo-signal brief — daily health summary             | Done                 |
| v1.4.0  | Release/readiness export compatibility               | Done                 |
| v1.5.0  | Review and memory export contract hardening           | Done                 |
| v1.6.0  | mqobsidian boundary verification                     | Done                 |
| v1.7.0  | Hermetic generated examples                          | Done                 |
| v1.7.1 | mq-agent canonical-store integration test fix | Done |
| v1.8.0 | Checkout-local exports and post-merge wiki publishing | Done |
| v1.9.0 | PR release mode and verification status | Done |

---

## Completed: v1.4.0 — Release/readiness export compatibility

Goal:

Make repo-signal the dependable repository readiness input for mq-agent release
status and mq-mcp Release Gate v2 without becoming the release gate engine.

Completed scope:

- [x] Define a stable `readiness.v1` export shape for MQ workflows
- [x] Include README, ROADMAP and CHANGELOG freshness signals
- [x] Include publish-readiness, docs hygiene and repo quality signals
- [x] Include version alignment and release metadata signals
- [x] Make the export easy for mq-agent and mq-mcp to consume as JSON
- [x] `docs/READINESS_SCHEMA.md` — full field reference and integration pattern
- [x] `examples/readiness/` — generated fixture outputs
- [x] 25 tests covering schema shape, version alignment, release gate logic

Boundary:

```text
repo-signal provides repo intelligence and readiness signals.
mq-mcp decides deterministic release gate status.
mq-agent presents operator workflow and next actions.
```

---

## Completed foundation

### v0.1.x — Useful local repo intelligence CLI

Goal:

Make repo-signal useful as a local CLI for inspecting and improving repositories.

Completed:

- [x] Add `repo-signal analyze`
- [x] Add `repo-signal inspect`
- [x] Add `repo-signal inspect --json`
- [x] Add `repo-signal doctor`
- [x] Add `repo-signal publish-checklist`
- [x] Add `repo-signal repoaware`
- [x] Add `repo-signal demo --generate`
- [x] Add README scoring
- [x] Add publish checklist
- [x] Add generated examples
- [x] Add GitHub Pages documentation
- [x] Add release script
- [x] Add packaging smoke tests
- [x] Add TestPyPI readiness docs
- [x] Add Trusted Publisher setup docs
- [x] Add PyPI publishing docs
- [x] Add semantic upload dry-run flow
- [x] Add integration docs for local assistant workflows

---

## Completed: v0.2.0 — Stable install story

Goal:

Make repo-signal installable, testable and believable as a daily CLI.

### Scope

- [x] Sync `VERSION`, `pyproject.toml`, README and CHANGELOG
- [x] Confirm latest GitHub release matches project version
- [x] Add `docs/PYPI.md`
- [x] Add `scripts/check-pypi-readiness.sh`
- [x] Add manual PyPI publish workflow
- [x] Configure PyPI Trusted Publisher on pypi.org
- [x] Create GitHub environment `pypi`
- [x] Publish to real PyPI
- [x] Verify `pipx install repo-signal` in clean environment — installs v0.2.0
- [x] Update README install section after real PyPI publishing
- [x] Keep local editable install documented for development
- [x] Keep TestPyPI workflow manual and gated

### Required verification

```bash
python3 -m pytest -q
repo-signal inspect .
repo-signal inspect --json . | python3 -m json.tool
repo-signal doctor
repo-signal publish-checklist . --fail-under 16
repo-signal demo --generate . --output examples/demo --force
scripts/check-generated-examples.sh
scripts/check-packaging.sh
scripts/check-testpypi-readiness.sh
scripts/check-trusted-publishing-setup.sh
scripts/check-pypi-readiness.sh
```

### Definition of done

- [x] `VERSION` matches release target
- [x] `pyproject.toml` matches release target
- [x] README install path is accurate
- [x] CHANGELOG has release entry
- [x] Packaging smoke test passes
- [x] TestPyPI path is documented
- [x] PyPI path is documented
- [x] GitHub Actions are green
- [x] GitHub release exists

---

## Completed: v0.2.1 — Version sync, source readability and release hygiene

Goal:

Make repo-signal easier to review, maintain and release.

This release should reduce friction before v0.3.0 contract work.

### Scope

- [x] Reformat raw README into normal markdown
- [x] Reformat raw `pyproject.toml` into normal TOML
- [x] Reformat long docs if needed
- [x] Add source readability check — `scripts/check-docs-consistency.sh`
- [x] Add version sync check — VERSION, pyproject, `__init__` agree
- [x] Add release metadata check — CHANGELOG guard in consistency check
- [x] Ensure roadmap, README and CHANGELOG agree
- [x] Ensure generated examples are current
- [x] Add proof section for current version — `## v0.2.1 status` in README
- [x] `.markdownlint.json` added

### Files to check

```text
README.md
CHANGELOG.md
ROADMAP.md
pyproject.toml
VERSION
release.sh
.github/workflows/*.yml
docs/*.md
examples/
```

### Definition of done

- [x] README is readable in raw mode
- [x] pyproject.toml is readable in raw mode
- [x] VERSION and pyproject agree
- [x] README and release badge agree
- [x] CHANGELOG includes current release
- [x] Generated examples are verified
- [x] Release check passes
- [x] GitHub Actions pass

---

## Completed: v0.3.0 — Stable repo intelligence contracts

Goal:

Make repo-signal the dependable backend contract for local AI-assisted
development workflows.

repo-signal should answer:

```text
What is this repo?
What state is it in?
What should happen next?
What context should an AI assistant receive?
```

### Primary focus

- Stabilize `inspect.v1`
- Stabilize `doctor.v1`
- Document JSON contracts clearly
- Keep CLI output human-readable
- Keep JSON output machine-readable
- Ensure generated examples match schemas
- Make downstream integrations fail safely on unknown schema versions

### Scope

- [x] `repo-signal inspect --json` produces valid `inspect.v1`
- [x] `repo-signal doctor --json` produces valid `doctor.v1`
- [x] Add schema validation tests — `tests/test_contracts.py` (14 tests)
- [x] `docs/INSPECT_SCHEMA.md` — full field reference
- [x] `docs/DOCTOR_SCHEMA.md` — full field reference, `schema` field added
- [x] `docs/INTEGRATIONS.md` — consumer examples for mqlaunch, mq-agent, mq-mcp, mq-hal
- [x] Integration examples for mqlaunch
- [x] Integration examples for mq-agent
- [x] Integration examples for mq-mcp
- [x] Integration examples for mq-hal
- [x] Failure behavior documented for unknown schema versions

### Integration contract rule

Consumers should not parse terminal text.

Consumers should prefer:

```bash
repo-signal inspect --json .
```

And check:

```json
{
  "schema": "inspect.v1"
}
```

Consumers must fail safely when the schema is unknown.

### Definition of done

- [x] `inspect.v1` documented
- [x] `doctor.v1` documented
- [x] Generated examples validate against expected shape
- [x] Integrations doc explains safe consumption
- [x] Release checklist passes
- [x] Packaging check passes
- [x] GitHub Actions pass
- [x] GitHub release `v0.3.0` exists

---

## Completed: v0.4.0 — mq ecosystem integration

Goal:

Make repo-signal useful as a shared repo intelligence layer for the mq ecosystem.

### Target consumers

```text
mqlaunch
mq-agent
mq-mcp
mq-hal
Bridget
```

### Planned scope

- [x] `docs/MQ_ECOSYSTEM.md` — architecture, consumer table, troubleshooting
- [x] `examples/integrations/inspect_safe.sh` — safe shell consumer
- [x] `examples/integrations/readiness_gate.sh` — CI gate script
- [x] `examples/integrations/mq_agent_consumer.py` — Python consumer for mq-agent
- [x] `tests/test_mq_ecosystem.py` — 10 integration smoke tests
- [x] Troubleshooting for missing repo-signal in PATH
- [x] CI/readiness gate examples

### Example target flow

```text
mqlaunch
  ↓
repo-signal inspect --json
  ↓
mq-agent / mq-hal
  ↓
release decision or improvement plan
```

### Definition of done

- [x] Integration docs exist
- [x] Integration examples exist and run
- [x] mq-agent safe consumer pattern documented and tested
- [x] CI/readiness gate example works
- [x] GitHub Actions pass

---

## Completed: v0.5.0 — Semantic repository memory hardening

Goal:

Make repo-signal the source of high-signal repo memory for AI assistants.

This should build on the existing semantic upload work, but make it safer,
clearer and easier to verify.

### Planned scope

- [x] Stabilize `repo-signal semantic-upload --dry-run` — verified output documented
- [x] Document required environment variables (`OPENAI_VECTOR_STORE_ID`, `OPENAI_API_KEY`)
- [x] Add dry-run proof output in `docs/SEMANTIC_MEMORY.md`
- [x] Add upload approval guidance — failure states and fix instructions
- [x] Add failure handling for missing vector store (exit 2, clear error)
- [x] Add failure handling for missing API key
- [x] Add mq-agent memory integration example
- [x] Add no-secret guarantee — documented and tested

### Safety rules

- No upload by default
- Dry-run first
- Never upload secrets
- Show file list before upload
- Show byte count before upload
- Show vector store target before upload
- Fail clearly when vector store is missing

### Definition of done

- [x] Semantic upload dry-run is stable
- [x] Upload behavior is explicitly gated (exits 2 if vector store missing)
- [x] Docs include real verified example output
- [x] mq-agent can consume the memory workflow
- [x] Tests cover missing env cases (12 tests)
- [x] GitHub Actions pass

---

## Completed: v0.6.0 — Unified report and export

Goal:

Make repo-signal outputs easier to share and compare.

### Completed scope

- [x] `repo-signal report [path] [--format text|markdown|json]` — unified report
- [x] `report.v1` JSON schema
- [x] `repo_signal/report.py` — `build_report`, `format_report`
- [x] `tests/test_report.py` — 17 tests
- [x] 134 tests total

### Possible commands

```bash
repo-signal report .
repo-signal report . --format markdown
repo-signal report . --format json
repo-signal compare ./repo-a ./repo-b
```

---

## Completed: v0.7.0 — Safe patch suggestion planning

Goal:

Help users understand possible improvements without mutating repositories
automatically.

### Completed scope

- [x] `repo-signal suggest [path] [--format text|markdown|json]` — safe patch suggestions
- [x] `suggest.v1` JSON schema for machine-readable integrations
- [x] `repo_signal/suggest.py` — `build_suggestions`, `format_suggestions`
- [x] No-write default — never touches the repository
- [x] Diff preview format per suggestion
- [x] Risk classification (low / medium / high)
- [x] Suggested commit grouping (docs / hygiene / release / testing / ci / pages)
- [x] `tests/test_suggest.py` — 23 tests including explicit no-mutation guarantees
- [x] `repo_suggest` tool registered in mq-agent TOOL_REGISTRY
- [x] `tasks/suggest.yaml` — mqlaunch task using 8 tools end-to-end
- [x] 157 tests pass

### Non-goals

- No automatic code rewriting
- No remote repository mutation
- No automatic commit
- No automatic push
- No destructive file changes

---

## Completed: v0.7.1 — Contract proof and docs completeness

Goal:

Prove that `report.v1` and `suggest.v1` contracts are documented, tested, and
verifiable — closing the gap between v0.7.0 and v1.0.0 stability.

### Completed scope

- [x] `docs/REPORT_SCHEMA.md` — full field reference for `report.v1`
- [x] `docs/SUGGEST_SCHEMA.md` — full field reference for `suggest.v1`, no-mutation guarantee
- [x] `docs/COMMANDS.md` — added `repo-signal report` and `repo-signal suggest` command entries
- [x] `examples/report/` — generated `report.v1.json`, `report.txt`, `report.md`
- [x] `examples/suggest/` — generated `suggest.v1.json`, `suggest.txt`, `suggest.md`
- [x] `release.sh` — added `report.v1` and `suggest.v1` schema checks
- [x] ROADMAP v0.6.0 title cleanup — "dashboard artifacts" → "unified report and export"
- [x] CHANGELOG v0.7.1

---

## v1.0.0 — Stable repo intelligence platform

Goal:

Lock CLI surface, contracts, docs, and release flow. No new commands until stable.

### What "stable" means for v1.0.0

```text
Stable CLI   = command names and flags do not change without major version bump
Stable JSON  = schema field names do not change without schema version bump
Stable docs  = every stable command has a schema doc, command doc, and example
Stable CI    = tests pass on every push, release.sh gates every release
Stable PyPI  = `pipx install repo-signal` installs a working version
```

### Stable commands (locked at v1.0.0)

```text
repo-signal analyze
repo-signal inspect / inspect --json    → inspect.v1
repo-signal doctor  / doctor --json     → doctor.v1
repo-signal publish-checklist
repo-signal report  / report --json     → report.v1
repo-signal suggest / suggest --json    → suggest.v1
repo-signal repoaware
repo-signal demo
```

### v1.0.0 checklist

**CLI freeze:**

- [x] No rename or removal of stable commands above before v2.0.0
- [x] `--help` output accurate for all stable commands
- [x] `--version` returns correct version

**Contract freeze:**

- [x] `inspect.v1` schema fields frozen
- [x] `doctor.v1` schema fields frozen
- [x] `report.v1` schema fields frozen
- [x] `suggest.v1` schema fields frozen
- [x] All four schemas documented in `docs/`

**Docs complete:**

- [x] Every stable command has an entry in `docs/COMMANDS.md`
- [x] `examples/` has generated output for all stable JSON commands
- [x] `docs/INTEGRATIONS.md` covers all four JSON contracts

**Release discipline:**

- [x] `release.sh` validates all four schema contracts
- [x] VERSION, pyproject.toml, `__init__.py` agree before every release
- [x] CHANGELOG has entry for every release
- [x] GitHub release exists for every tagged version
- [x] `pipx install repo-signal` works

**Quality gates:**

- [x] Full test suite passes on every push
- [x] Green CI on main
- [x] `repo-signal publish-checklist . --fail-under 16` passes

### Not in v1.0.0 scope

- New commands (wiki, roadmap, positioning, hygiene, ask, readme are not stable)
- Breaking changes to stable commands
- Dashboard export
- Repo comparison mode
- TUI or GUI

---

## v1.1.0 — Symbolic intelligence exports — Done

Goal:

Make repo-signal the preprocessing and repository-intelligence layer for the mq
ecosystem without becoming a review or cognition engine.

- [x] `symbol_index.v1` — public symbols, file inventory, ownership hints
- [x] `callgraph.v1` — import/source dependency graph, hub files, per-file maps
- [x] `repo_summary.v1` — compact repo context for AI consumer injection
- [x] `risk_map.v1` — structural risks (large files, no tests, high fan-in, missing docs)
- [x] `repo-signal export` CLI command with selective pack flags
- [x] `docs/EXPORT_SCHEMAS.md` — full field reference and mq-mcp integration pattern
- [x] `examples/exports/` — generated output for all four schema contracts
- [x] 31 tests in `tests/test_exports.py` (schema, fields, selective, CLI smoke)

### Non-goals (unchanged)

- No review generation
- No architecture reasoning runtime
- No prompt framework
- No repository mutation

---

## v1.2.0 — mq-mcp pack merge integration

Goal:

Verify and prove that mq-mcp correctly consumes the `.repo-signal/exports/`
packs produced by `repo-signal export`, and that the full pipeline from
repo-signal output to mq-mcp callgraph enrichment works end-to-end.

The integration hook already exists in mq-mcp
(`callgraph_builder._try_merge_repo_signal_packs`). This release closes the
loop on the v1.1.0 symbolic exports by proving they are actually consumed
downstream.

### Integration flow

```text
repo-signal export .
  ↓
.repo-signal/exports/
  ├── callgraph.json      (callgraph.v1)
  ├── symbol_index.json   (symbol_index.v1)
  ├── repo_summary.json   (repo_summary.v1)
  └── risk_map.json       (risk_map.v1)
  ↓
mq-mcp callgraph_builder._try_merge_repo_signal_packs()
  ↓
enriched callgraph data for review and architecture tools
```

### Planned scope

- [x] End-to-end smoke test: `repo-signal export` → `.repo-signal/exports/` → mq-mcp merge reads all four packs
- [x] Verify schema fields consumed by mq-mcp match what repo-signal emits
  - `callgraph.v1` edges `{source, target, relation}` and `hub_files`
  - `symbol_index.v1` flat symbols `{name, kind, file_path, is_public}`
  - `repo_summary.v1` compact context blob
  - `risk_map.v1` structural risks list
- [x] `docs/MQ_MCP_INTEGRATION.md` — step-by-step guide with verified example output
- [x] Add `examples/integrations/mq_mcp_pack_merge.sh` — runnable smoke script
- [x] Add `repo_signal_status` field to `docs/EXPORT_SCHEMAS.md`
- [x] Confirm graceful degradation when `.repo-signal/exports/` is absent

### Non-goals

- No changes to stable v1.1.0 export schemas
- No new export pack types in this release
- No mq-mcp internal refactoring

### Definition of done

- [x] All four v1 schema packs verified against mq-mcp consumer field expectations
- [x] End-to-end smoke script runs without error on at least one mq ecosystem repo
- [x] Integration guide exists in `docs/`
- [x] CHANGELOG has entry for v1.2.0
- [x] GitHub release `v1.2.0` exists
- [x] GitHub Actions status is tracked by the current release readiness checklist

---

## v1.5.0 — Review and memory export contract hardening

Goal:

Make the existing mqobsidian exports dependable integration contracts without
turning repo-signal into a durable memory store or review engine.

### Deliverables

Release status at deliverable level. The checkbox sections below are the
executable work; nothing here adds a requirement that is not already one of
them.

| | Deliverable | Covers | Status |
|---|---|---|---|
| **A** | Public contract integrity | `repo-review.v1` and `memory-observation.v1`: fixtures, release checks, redaction, failure isolation | P0 — **done** |
| **B** | CLI truth and discoverability | Command registry, help/dispatch/docs parity, installed entrypoint | P1 — **done** |
| **C** | mqobsidian boundary verification | Temp-vault smoke tests, observation append, ownership and failure behavior | Deferred to v1.6.0 |
| **D** | Release readiness / v1.5.0 closure | README/ROADMAP/CHANGELOG/VERSION parity, verification on supported Python versions | **Done** |

### Verified starting point

- [x] `repo-signal review-export` writes a fresh `inspect.v1` result as
  `repo-review.v1` below mqobsidian `reviews/`
- [x] Review export preserves `source_schema: inspect.v1`
- [x] Review export refuses accidental overwrite unless `--force` is explicit
- [x] Review export has focused unit and CLI tests
- [x] `memory-observation.v1` emission is opt-in and failure-isolated

### P0 — Lock the public contracts (deliverable A — done)

- [x] Add `docs/REVIEW_EXPORT_SCHEMA.md` with fields, provenance, path rules and
  overwrite behavior for `repo-review.v1`
- [x] Add a generated, public-safe `repo-review.v1` fixture under `examples/` —
  `examples/review-export/repo-review.v1.md`, rendered from fixed synthetic
  input by `scripts/generate-review-fixture.py` so it cannot churn on every
  commit; `--check` detects drift
- [x] Add `repo-review.v1` to `release.sh` contract checks — new
  `mqobsidian export contracts` section verifies the fixture is current,
  declares `schema: repo-review.v1`, preserves `source_schema: inspect.v1`, and
  that neither exporter emits a machine-local path
- [x] Document `memory-observation.v1` producer fields and the explicit boundary:
  observations are proposals, not promoted memory —
  `docs/MEMORY_OBSERVATION_SCHEMA.md`, with every field verified against a real
  emitted record
- [x] Add focused tests for observation schema, no-issue behavior, opt-in gating
  and write-failure isolation — `tests/test_memory_emit.py` (21 tests)
- [x] Verify both exporters reject or redact machine-local paths and secret-like
  values in generated artifacts — `evidence.reference` embedded an absolute
  local path; now a shape invariant in `repo_signal/redaction.py` covering POSIX,
  Windows drive, UNC and `~` forms. `repo-review.v1` already satisfied it by
  construction and is now guarded by tests

### P1 — Keep CLI truth synchronized (deliverable B — done)

- [x] Define the command list once and reuse it for help, dispatch validation and
  command documentation checks — `repo_signal/commands.py` is the single
  declaration; `--help` and the unknown-command fallback are generated from it,
  and `tests/test_command_registry.py` holds dispatch and docs to the same list
- [x] Ensure `--help` includes every dispatched command. The commands actually
  missing were `brief`, `readiness` and `portfolio`; `export`, `review-export`
  and `suggest` were already listed when this item was written
- [x] Add a test that every dispatched top-level command is discoverable in
  `--help`
- [x] Add a docs consistency check covering README examples and
  `docs/COMMANDS.md` — also added the five reference sections that were missing
  (`brief`, `export`, `readiness`, `readme`, `scan`)
- [x] Verify source execution and the installed `repo-signal` entrypoint on
  supported Python versions — full suite green locally on 3.11 and 3.14, and
  `.github/workflows/tests.yml` runs it on 3.11 and 3.12. The registry tests
  also pass on 3.12 under `unittest`, which is how they were checked against a
  local interpreter that has no pytest installed
- [x] Make `<command> --help` print usage instead of falling through to the
  option parsers. `brief`, `readiness` and `portfolio check` answered
  `Unknown option` and exited 2; `wiki --help` was worse, treating `--help` as
  a repository path and reporting on a repo by that name

### Definition of done (deliverable D)

- [x] Full test suite passes on supported Python versions — `331 passed, 219
  subtests` on 3.11, 3.12 and 3.14, each from a clean venv holding only the
  package and pytest, which is what CI installs
- [x] `repo-signal --help` matches the live command surface — all 26 top-level
  commands are generated from `repo_signal/commands.py`, and
  `tests/test_command_registry.py` holds dispatch, docs and README to the same
  list
- [x] Review and observation contracts have docs, tests and public-safe examples
- [x] Release checks validate both mqobsidian export paths
- [x] README, ROADMAP, CHANGELOG and VERSION agree on v1.5.0 —
  `scripts/check-docs-consistency.sh` also covers `.mq/repo-contract.json`
- [x] Align the published support claim with the tested matrix: `pyproject.toml`
  classifiers listed Python 3.11 only, while `requires-python` is `>=3.11` and
  CI runs the full suite on 3.11 and 3.12. The metadata under-claimed what is
  actually verified; the 3.12 classifier is now declared
- [x] GitHub Actions are green before release — Tests (3.11 and 3.12), Docs
  consistency, Packaging, Generated examples, Publish checklist and
  Markdownlint all pass on the release-closure branch

### Non-goals

- No memory scoring or promotion in repo-signal
- No review generation or architecture reasoning runtime
- No automatic commit, push or remote vault mutation
- No new export schema unless an existing contract cannot be extended safely

---

## v1.6.0 — mqobsidian boundary verification

Goal:

Prove the repo-signal → mqobsidian boundary end to end, and remove the last
place where a test reads implicit machine context instead of explicit input.

Carried over as deliverable C of v1.5.0, which shipped the contracts
themselves. Deferring it was deliberate: the contracts are verified by fixtures
and unit tests, while the items below need a temporary vault and a rename-proof
test suite, and neither gates the contract guarantees v1.5.0 makes.

### Deliverables

- [x] Add a temporary-vault smoke test for inspect → review export → schema read
  — `tests/test_mqobsidian_boundary.py::TestReviewExportSmoke`, covering the
  library round trip and the full CLI path
- [x] Add a temporary-vault smoke test for inspect → observation append without
  touching durable notes — `TestObservationSmoke` asserts the run creates
  *only* the observation surface and leaves a pre-existing note byte-identical
- [x] Document ownership: repo-signal produces signals; mqobsidian stores them;
  mq-agent owns scoring, promotion and workflow orchestration —
  `docs/MQOBSIDIAN_BOUNDARY.md`, with the rules asserted in tests rather than
  only stated
- [x] Document failure behavior for a missing vault, unwritable output and an
  unknown source schema. Writing it down found a defect: `PermissionError` is
  neither `FileNotFoundError` nor `FileExistsError`, so an unwritable vault
  escaped the CLI handler and printed a traceback. It now reports like every
  other vault fault
- [x] Add one integration example that uses `MQ_OBSIDIAN_DIR` and contains no
  user-specific absolute path — `examples/integrations/mqobsidian_export.sh`,
  driven through all five of its paths
- [x] Remove the checkout-name dependency in the test suite. Three tests
  (`test_mq_ecosystem.py`, `test_review_export.py`, `test_semantic_upload.py`)
  assume the checkout directory is named `repo-signal` and fail in any other
  directory — found by verifying commits in a `git worktree`. Same class as the
  shell-discovery defect: the test reads implicit machine context instead of
  explicit input. Acceptance: the full suite MUST pass when the checkout
  directory basename is not `repo-signal` — met, and enforced by the
  `renamed-checkout` CI job rather than left to memory

### Definition of done

- [x] Both smoke tests run without touching a durable vault — verified by
  snapshotting a real 8,977-file vault before and after a full suite run and
  diffing it; the tests redirect `HOME` as well as `MQ_OBSIDIAN_DIR`
- [x] The full suite passes from a checkout directory with any basename
- [x] Ownership and failure behavior are documented, not implied

---

## v1.7.0 — Hermetic generated examples

Goal:

Make the committed examples a function of the repository, not of the machine
that generated them.

### The defect

`scripts/generate-examples.sh` renders examples from a live `repo-signal`
scan of the working tree, and the scanner counts what is on disk rather than
what git tracks. Gitignored, machine-local directories therefore reach a
committed, public artifact — by name.

Reproduced on a clean clone, with identical tracked state and only two
gitignored directories added:

```text
- Files: 244                                    + Files: 246
- Top directories: . (17), .claude (1),         + Top directories: . (17), .claude (1),
    .github (12), .mq (6), bin (1), docs (46)       .codegraph (1), .cursor (1), .github (12), ...
```

`.cursor/` and `.codegraph/` are untracked and ignored. They still appear.
This was found while fixing the screenshot label: regenerating the examples on
a developer machine would have published both directory names, so the one
affected line was edited by hand instead.

Same class as two defects already fixed:

- `wiki export` read off the filesystem and leaked gitignored filenames into
  pages meant for a public wiki. Fixed in v1.5.0 by reading only tracked
  files — the precedent for this work.
- The test suite read its checkout directory's name instead of its own input.
  Fixed in v1.6.0.

Each time, output depended on ambient machine state instead of explicit,
tracked input.

### Requirement

```text
Generated examples MUST be derived from tracked/public-safe repository state,
not arbitrary files present in the developer's working tree.
```

### Deliverables

- [x] Decide the boundary — **the scan asks git what belongs to the repository**,
  rather than the generator rendering from a separate view. Allowed is tracked
  plus untracked-not-ignored: work in progress is part of the repo, it just is
  not committed yet; anything the repo told git to ignore is not. This replaces
  a hand-maintained `IGNORE_DIRS` denylist that could never keep up — 259
  tracked files here against 2,604 ignored ones, with `.repo-signal/`,
  `.cursor/` and `.codegraph/` all missing from the list
- [x] Make `scripts/generate-examples.sh` produce identical output regardless
  of untracked or gitignored content in the working tree — fixed at the scan,
  so all six generated surfaces inherit it at once
- [x] Add a test that creates gitignored directories and asserts the generated
  output is unchanged — `tests/test_scanner_hermeticity.py`, which also holds
  the committed examples to the invariant
- [x] Audit the other generators. `generate-review-fixture.py` renders from
  fixed synthetic input and was already hermetic; `generate_screenshots.py`
  renders CLI output, so it inherits the fix. The audit found **two more
  filesystem walks** instead: `repoaware/ranking.py` and
  `repoaware/context_builder.py`, each with its own denylist. Both now ask git
  the same question — the tree walk was also non-deterministic, since it used
  `find`, whose order is not stable across filesystems

### Definition of done

- [x] Acceptance: create `.cursor/`, `.codegraph/` and one other gitignored
  directory, run the generator, and the output MUST be identical to the output
  produced without them — verified in this checkout, byte-identical
- [x] No committed example names a file or directory git **ignores**. Refined
  deliberately from "does not track": an untracked file that is not ignored is
  work in progress and belongs in a scan, so excluding it would make the tool
  wrong to be hermetic. Two real leaks were closed —
  `examples/inspect/inspect.txt` published `.repo-signal (9)` among its top
  directories, and `examples/exports/symbol_index.json` carried
  `.repo-signal/chroma/chroma.sqlite3` nine times
- [x] The check runs in CI, so the guarantee is enforced rather than
  remembered. The ignored set is asked of git, not hard-coded, so a new local
  tool directory is covered the day it appears

### Non-goals

- No `inspect.v2`. `inspect.v1` is byte-stable and its text layer now says
  exactly what it measures. Separating `exists` from `has_content` is worth
  doing only if a real consumer needs it, and then as a new field or a new
  schema version — never as a changed meaning for `exists`
- No further contract changes in v1.6.x

---

## Long-term ideas

These are intentionally not scheduled yet.

- repo comparison mode
- reusable GitHub Actions workflow
- dashboard export
- public portfolio report
- repo health history
- generated architecture diagrams
- mq ecosystem dashboard
- safe patch planning UI
- local TUI
- semantic memory comparison between releases
- repo quality trend analysis
- multi-repo morning brief
- integration with mq-ums
- integration with macos-scripts release-check
- generated demo videos or GIFs

---

## Design principles

repo-signal should remain:

- local-first
- script-friendly
- contract-driven
- safe by default
- useful without API keys
- helpful with AI context
- small enough to understand
- stable enough for other tools to consume
- readable in raw source form
- explicit about what it can and cannot do

repo-signal should produce signals.

It should not become an unsafe repo mutation engine.

---

## Safety principles

repo-signal must never:

- mutate repositories silently
- commit automatically
- push automatically
- upload memory silently
- hide generated changes
- require API keys for basic checks
- treat AI output as automatically trusted
- make downstream tools parse unstable terminal text

Every public-facing feature should have:

- command example
- docs link
- test or verification step
- changelog entry
- generated example when useful
- JSON contract when intended for integrations

---

## Release readiness checklist

Before creating a release, verify:

```bash
git status
python3 -m pytest -q
repo-signal inspect .
repo-signal inspect --json . | python3 -m json.tool
repo-signal doctor
repo-signal publish-checklist . --fail-under 16
repo-signal demo --generate . --output examples/demo --force
scripts/check-generated-examples.sh
scripts/check-packaging.sh
scripts/check-testpypi-readiness.sh
scripts/check-trusted-publishing-setup.sh
scripts/check-pypi-readiness.sh
```

A release should only be created when:

- tests pass
- `inspect` works
- `inspect --json` returns `schema: inspect.v1`
- `doctor` works
- `publish-checklist` passes
- generated examples are current
- README links to current docs
- CHANGELOG has an entry for the release
- VERSION and pyproject.toml agree
- GitHub Actions are green after push

---

## Current recommended next step

```text
Undecided — no next release version or scope is assigned
```

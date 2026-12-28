---
name: verifier-repo-signal
description: Verify a repo-signal change through the real CLI against an isolated temporary Git repo, inspecting JSON, text, scores or export files and neighbouring failure paths. Use when asked whether inspect, doctor, report or symbolic export changes really work. Not for running test suites, release gates, cloud memory refreshes or whole-stack health checks.
---

# Verify repo-signal runtime

Run the changed CLI and read what it produces. Report findings; fix only when
the task includes fixing. Passing tests do not replace runtime evidence.

## Evals

### Should trigger

- "verify that inspect JSON still describes a dirty repo correctly"
- "does this doctor scoring fix really work before I commit?"
- "check that the new export packs contain the changed symbols"

### Should not trigger

- "run the repo-signal tests" — follow the repo's Tests And Gates
- "refresh the OpenAI vector store" — use `semantic-memory-maintainer`
- "change scoring weights" — use `scoring-contract-maintainer`
- "MQ stack status" — use the stack's status workflow

## Identify the claim

Read current repo instructions, then inspect Git status, the commits in
origin/main..HEAD and the diff against origin/main, including untracked files.
Follow the changed code to its CLI command; do not call internal functions as
a substitute for running the program. If no runnable claim exists, report
SKIP. For an already merged fix, name the commit or comparison explicitly.

## Run the chosen checkout

The current `bin/repo-signal` wrapper hardcodes the checkout under HOME.
Neither that wrapper nor a command on PATH proves which source was run. From
the checkout being verified, use a Python 3.11+ interpreter already installed:

```bash
VERIFY_CHECKOUT="$PWD"
VERIFY_PYTHON="$PWD/.venv/bin/python"
"$VERIFY_PYTHON" -c 'import sys; assert sys.version_info >= (3, 11), sys.version'
rs() {
  REPO_SIGNAL_EMIT_MEMORY=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$VERIFY_CHECKOUT" \
    "$VERIFY_PYTHON" -m repo_signal.cli "$@"
}
rs --help
```

If that environment is absent, select another existing Python 3.11+ interpreter
and disclose it. Do not silently install packages or sync an environment shared
with a service. Missing dependencies block the affected path, not every probe.
The explicit memory flag prevents inherited opt-in from writing fixture results
into mqobsidian. Default inspect/doctor/report are static analysis; do not add
--verification, AI queries, uploads or embedding calls to these baseline probes.

## Use an isolated repo

The helper creates a committed tiny Python repo only under an empty directory.
It disables Git hooks and signing for its fixture operations, and uses no global
Git identity. Run it with the same interpreter:

```bash
VERIFY_DIR="$(mktemp -d)"
"$VERIFY_PYTHON" skills/verifier-repo-signal/scripts/create-fixture.py "$VERIFY_DIR"
rs inspect "$VERIFY_DIR/repo" --json > "$VERIFY_DIR/inspect.json" 2> "$VERIFY_DIR/inspect.err"
"$VERIFY_PYTHON" -m json.tool "$VERIFY_DIR/inspect.json"
rs doctor "$VERIFY_DIR/repo" --json
rs report "$VERIFY_DIR/repo" --format json
```

Capture each command's exit code separately; a pipe's last exit code can hide
CLI failure. Check schema inspect.v1, doctor.v1 or report.v1 as applicable, the
target repo identity and fields involved in the change. A clean fixture should
be reported clean. Modify its tracked README, inspect again, and verify dirty
state. Do not require a fixed numerical score: assert the changed rule, expected
missing-data semantics or a controlled before/after difference.

Label this fixture evidence. It does not show real repo readiness, CI health,
model access, or a functioning MQ integration. An exit code of zero can still
carry issues or unavailable data; read the payload.

## Verify exports only when relevant

Symbolic export writes files. Redirect it explicitly instead of using its
default target-repo output directory:

```bash
rs export "$VERIFY_DIR/repo" --all --output "$VERIFY_DIR/packs"
```

Read the emitted files, validate their declared schema and check real fixture
symbols such as greet, not just file existence. Run twice to exercise existing
output. If robustness to old or damaged output is the claim, damage only a
copy under the temporary directory and rerun. Do not require byte-identical
results when timestamps or documented provenance can change.

For scoring/report changes use the minimal fixture that reaches the changed
rule. For text changes capture the affected text too, with NO_COLOR=1 and,
when relevant, env -u NO_COLOR for a colour comparison. Do not rerun an entire
test suite as this skill's evidence.

## Probe a neighbouring failure

Choose a probe relevant to the change, for example:

```bash
rs inspect "$VERIFY_DIR/repo" --definitely-unknown
rs report "$VERIFY_DIR/repo" --format not-a-format
rs inspect "$VERIFY_DIR/missing" --json
```

Read both stdout and stderr. Unknown options/formats must fail visibly with
non-zero exit status. Missing-path behavior must not imply a healthy existing
repo: inspect may return structured missing-data output instead of an error.
Treat tracebacks or unparseable --json output as findings, not as success.

## Before/after and boundaries

Extract the chosen base commit with git archive into another temporary directory
for a comparison. Change VERIFY_CHECKOUT to that extracted root and run the
module with the same interpreter and fixture. Do not use the home-bound wrapper
for the old version. Label runtime differences caused by unavailable dependencies.

Never publish, push, upload, create workflows, write to the real vault or export
to a real repo merely to verify this change. Command names such as actions,
review-export, semantic-upload and export-codex are not read-only analysis.
The skill grants no authorization for those operations.

Keep raw captures and fixtures outside the source repo. Compare Git status before
and after the probes, preserving pre-existing changes. Do not reset or clean a
user repo. Clean up only temporary artifacts this run created. Redact private
paths, hosts and credentials from shared evidence; never promote fixtures into
durable MQ memory.

## Report

Lead with PASS, FAIL, BLOCKED or SKIP, then state the claim. Give each command,
exit code and short evidence excerpt, label fixture use, and name skipped paths.
Separate static scoring, export contents and actual live-integration evidence.
Do not infer release readiness from a single successful fixture inspection.

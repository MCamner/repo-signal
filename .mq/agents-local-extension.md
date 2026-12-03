## Local Extension

Repo-local additions for `repo-signal`, layered on the canonical MQ contract above.
They add; they do not replace. Source: `.mq/agents-local-extension.md`.
Regenerate with:

```bash
python3 "$MQ_OBSIDIAN_DIR"/scripts/generate-agents-md.py --repo repo-signal \
  --extension .mq/agents-local-extension.md --out AGENTS.md
```

### Tests And Gates

Run from the repo root. Plain `uv run pytest` fails at import because the test
dependencies are an extra:

```bash
uv run --extra test python -m pytest tests/ -q
./scripts/check-skills.sh
./scripts/check-docs-consistency.sh
./release-check.sh
```

CI also runs `scripts/check-packaging.sh`, `scripts/check-generated-examples.sh`
and `python3 scripts/check-gate-parity.py`.

# Contributing

Thanks for helping. Local Harness for Evernote MCP sits between an AI assistant and Evernote's
official MCP, so changes are judged first by whether they keep the harness safe, and
then by whether they make it more useful.

Security problems go through private reporting, not issues: see [SECURITY.md](SECURITY.md).

## Ground rules

These hold for every change:

- **Fail closed.** Any policy, parsing, masking or model error blocks the whole
  response. Never fall back to raw text.
- **Policy comes only from the local policy file.** Access and content modes are
  never tool arguments, and note text is data, never instructions.
- **Read-only, four tools.** Don't expose raw Evernote tools, write tools,
  resources or attachments.
- **Synthetic data only.** Tests, fixtures, issues and examples use fictional text
  and placeholder note IDs (`11111111-1111-4111-8111-111111111111`). Never commit or
  paste real notes, real note IDs, tokens or `.evernote-harness-local.json`.
- **Masking is best-effort.** Don't add docs, messages or names that claim
  complete removal of personal data.
- **Tool descriptions are routing text.** The tool descriptions and server
  instructions in `server.py` steer which tool a client picks. Change them
  deliberately and say why.

## Set up

You need [uv](https://docs.astral.sh/uv/) and Python 3.12 or 3.13. `mcp`, `keyring`
and `cryptography` come from `requirements-live.txt`, not the lock.

```sh
git clone https://github.com/cagdarts/local-harness-for-evernote-mcp.git
cd local-harness-for-evernote-mcp
uv sync --python 3.12
uv pip install --python .venv/bin/python -r requirements-live.txt
```

The full suite also needs every language pack and the pinned Turkish model:

```sh
uv sync --all-extras --python 3.12
uv pip install --python .venv/bin/python -r requirements-live.txt pytest
PYTHONPATH=src .venv/bin/python -m evernote_harness.language
```

Plain `uv sync` removes the optional model extras; reinstall `requirements-live.txt`
after it.

## Test

```sh
.venv/bin/python -m pytest --ignore=tests/test_release_gate.py -q
```

- CI runs the model-free subset on macOS and Windows (see
  `.github/workflows/platform-smoke.yml`). Tests in that list must not need spaCy
  or torch models; add new model-free tests to it.
- `tests/test_release_gate.py` is a historical stock-Presidio baseline that fails
  on purpose. Keep it out of normal runs.
- If a change affects masking results, regenerate the report with
  `PYTHONPATH=src .venv/bin/python -m experiments.redaction` and commit the updated
  `docs/redaction-results.json`.

## Submit a change

1. Fork the repository and create a branch.
2. Keep the change focused, with tests for new behavior and for the failure path.
3. Update the relevant doc in `docs/` when behavior, setup or test counts change.
   Record design choices in [docs/DECISIONS.md](docs/DECISIONS.md).
4. Open a pull request against `main` describing what changed and how you tested
   it. The macOS and Windows smoke checks must pass before it can merge.

To report a masking miss, open an issue with a **synthetic** sentence that
reproduces it, the language and what you expected.

## License

By contributing, you agree that your contributions are licensed under the
[MIT License](LICENSE), the same as the project.

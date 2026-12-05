# Security policy

Local Harness for Evernote MCP decides what an AI assistant can read from Evernote, so a flaw
in it can expose private notes. Please report security problems privately.

## Reporting a vulnerability

Use GitHub's private reporting: open the repository's **Security** tab and choose
**Report a vulnerability**. Do not open a public issue, discussion or pull request
for a suspected vulnerability.

Include:

- what you did, what you expected and what happened;
- the version or commit, your operating system and the AI client you used;
- a minimal reproduction using **synthetic notes, fictional text and placeholder
  IDs only**.

Never include real note content, real note IDs, OAuth tokens, keychain entries or
your `.evernote-harness-local.json` in a report.

This is a preview release maintained on a best-effort basis. There is no bug bounty
and no guaranteed response time. Reports are acknowledged and fixed as quickly as
the maintainer can; please allow time for a fix before disclosing publicly.

## Supported versions

Only the latest commit on `main` receives fixes.

## In scope

Problems in this project's own code that break its stated guarantees, for example:

- reading a blocked note, or a note outside single-note mode, through any tool;
- changing the access or content mode from a tool argument or from note text;
- raw, unmasked text reaching the assistant after a masking, parsing or model error
  (the harness must fail closed);
- upstream errors, tool arguments, tracebacks or tokens appearing in tool responses;
- any write, raw Evernote, resource or attachment capability becoming reachable;
- an OAuth grant broader than read-only, or credentials stored outside the OS
  credential store;
- the local OAuth callback accepting forged or cross-site requests.

## Out of scope

Report these as ordinary issues, with synthetic examples only:

- **Masking misses or over-masking.** Masking is best-effort and documented as such
  ([REDACTION.md](docs/REDACTION.md)); a missed name or address is a quality bug,
  not a vulnerability, unless it comes from failing open after an error.
- Behavior of Evernote's official MCP, the AI client or provider, or the
  third-party language models.
- Access through a separate, direct Evernote connection configured in the same
  client. That connection bypasses the harness by design
  ([client limits](docs/CLIENT_COMPATIBILITY.md)).
- Attacks that require control of your computer, your user account or your
  policy file.

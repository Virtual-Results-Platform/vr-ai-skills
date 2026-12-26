# vr-ai-skills

Claude Code plugin marketplace with Virtual Results' member-facing skills and website connector. Members who use
Claude Code install from it; `docs/install.md` is their setup page. Layout and how to add a skill: README.

## Setup and test

Nothing to install. `python3 tests/check.py` checks the manifests and skill front matter.

## Release

A merge to `master` is the release: installed copies pick it up on `/plugin marketplace update`.
Bump the plugin's `version` in its `plugin.json` when its content changes. Roll back by reverting the merge.

## Do not

- Put keys or member data here. The connector signs in through the browser.
- Change the connector URL or skill behaviour without the owner of the website MCP agreeing.

## Gaps

No CI runs the check, and `codex/` is empty.

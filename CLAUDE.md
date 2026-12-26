# vr-ai-skills

Claude Code plugin marketplace for Virtual Results: skills plus the website MCP connection. `README.md` lists the plugins.

- Cloud sessions: nothing to install, no `.env`. Everything here is editable from a cloud session.
- Check: `python3 -m json.tool .claude-plugin/marketplace.json`, and every `source` it lists must hold `.claude-plugin/plugin.json` with the same `name`.
- Release: merging to `master` is the release; installed copies update with `/plugin marketplace update vr-ai-skills`. Roll back with a revert.
- Don't put keys or member data here; `vr-website` signs in through the browser.

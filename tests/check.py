#!/usr/bin/env python3
"""Every listed plugin exists, its names match, and its JSON and skill front matter parse."""
import json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parents[1]
market = json.loads((root / ".claude-plugin/marketplace.json").read_text())
bad = []
listed = set()
for p in market["plugins"]:
    d = root / p["source"]
    listed.add(d.name)
    manifest = d / ".claude-plugin/plugin.json"
    if not manifest.is_file():
        bad.append(f"{p['name']}: no plugin.json")
        continue
    m = json.loads(manifest.read_text())
    if m.get("name") != p["name"] or not m.get("version"):
        bad.append(f"{p['name']}: plugin.json name or version")
    if (d / ".mcp.json").is_file():
        json.loads((d / ".mcp.json").read_text())
    for s in d.glob("skills/*/SKILL.md"):
        fm = re.match(r"---\n(.*?)\n---\n", s.read_text(), re.S)
        if not fm or f"name: {s.parent.name}" not in fm.group(1) or "description:" not in fm.group(1):
            bad.append(f"{s.relative_to(root)}: front matter")
for d in (root / "claude/plugins").iterdir():
    if d.name not in listed:
        bad.append(f"{d.name}: not listed in marketplace.json")
print("\n".join(bad) or f"ok: {len(listed)} plugins")
sys.exit(1 if bad else 0)

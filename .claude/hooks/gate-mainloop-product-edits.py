#!/usr/bin/env python3
"""PreToolUse gate: in an unattended run, the main loop may not hand-edit source code.

The main loop's job is to orchestrate and build the machine (workflow scripts, plans), not to write the product's source itself; source changes go through a workflow (implement -> independent review -> commit). This blocks the main loop from directly editing source-code files, while leaving docs, config, its scratchpad scripts, and .claude/ freely editable so it can still plan, adjudicate, and drive.

It decides "is this source code" by file EXTENSION, not by directory name. A directory allowlist (src/, entrypoints/, ...) does not generalize: it misses Go (cmd/, internal/), root-level packages, test dirs (e2e/), and code laid out any other way, and it is language-specific. An extension list is cross-language and layout-agnostic: a .ts/.py/.rs/.go/... file is source no matter where it lives. Docs (.md, ...) and config (.json/.yaml/.toml, ...) are not source extensions, so they pass; workflow scripts written under a scratchpad/temp path pass even though .js/.py are source extensions, because that is where the machine lives.

Scope: only unattended runs, and only the MAIN loop (subagent/workflow calls carry agent_id and pass - they ARE the pipeline). Attended sessions do nothing. Deny is a per-call block with a reason fed to the model, so it re-routes rather than gets trapped. Both lists are env-overridable (MAINLOOP_CODE_EXTENSIONS, MAINLOOP_ALLOW_PATHS) for a project that needs it.
"""
import json
import os
import re
import sys

# Source-code extensions blocked for the main loop. Cross-language; extend via MAINLOOP_CODE_EXTENSIONS.
CODE_EXTENSIONS = set(os.environ.get(
    "MAINLOOP_CODE_EXTENSIONS",
    "ts,tsx,js,jsx,mjs,cjs,py,rb,php,go,rs,java,kt,kts,scala,clj,ex,exs,erl,hs,ml,swift,cs,c,cc,cpp,cxx,h,hh,hpp,m,mm,lua,r,dart,sh,bash,zsh,sql,css,scss,sass,less,vue,svelte,astro",
).split(","))

# Paths that hold the machine and notes rather than the product: the main loop edits these directly even
# when the file has a source extension (its workflow scripts, its own config, its scratch notes).
ALLOW_PATHS = os.environ.get("MAINLOOP_ALLOW_PATHS", r"(^|/)\.claude(/|$)|/scratchpad/|/(private/)?tmp/|/var/folders/")

REASON = "Unattended run: implement product-source changes through a workflow rather than by hand, because a hand-edit in the main loop skips the independent review step and drifts uncaught when no one is watching. Use the working model prescribed in @~/.claude/CLAUDE.md. Edit workflow scripts, plans, docs, and config directly as much as you want; product source goes through that pipeline."


def is_unattended():
    return os.environ.get("CLAUDE_CODE_REMOTE") == "true" or bool(os.environ.get("CLAUDE_CODE_BRIDGE_SESSION_ID"))


def is_source_code(path):
    if re.search(ALLOW_PATHS, path):
        return False
    base = os.path.basename(path)
    ext = base.rsplit(".", 1)[-1].lower() if "." in base else ""
    return ext in CODE_EXTENSIONS


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except ValueError:
        return 0
    if payload.get("agent_id"):
        return 0
    if payload.get("tool_name") not in ("Edit", "Write", "MultiEdit"):
        return 0
    if not is_unattended():
        return 0
    path = (payload.get("tool_input") or {}).get("file_path", "")
    if not path or not is_source_code(path):
        return 0
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": REASON}}))
    return 0


if __name__ == "__main__":
    sys.exit(main())

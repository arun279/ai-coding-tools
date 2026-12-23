# AI Coding Tools

A collection of configurations, prompts, and tools that I use to enhance my AI-assisted development workflow.

## Agent Configurations

A versioned copy of the configuration I use on my machine. Paths mirror the home directory, so `.claude/settings.json` here is `~/.claude/settings.json` there.

| Path | Purpose |
|------|---------|
| [`.claude/CLAUDE.md`](.claude/CLAUDE.md) | Global instructions for [Claude Code](https://claude.com/claude-code) |
| [`.claude/settings.json`](.claude/settings.json) | Hooks, status line, plugins, and preferences |
| [`.claude/hooks/self-audit.py`](.claude/hooks/self-audit.py) | Periodically prompts the agent to re-read its instructions and report its real context usage |
| [`.codex/AGENTS.md`](.codex/AGENTS.md) | Global instructions for [Codex](https://github.com/openai/codex) |
| [`.codex/config.toml`](.codex/config.toml) | Model, sandbox, plugin, and MCP server settings |

Some things are left out on purpose:

- Credentials, session history, caches, and other runtime state
- Skills and plugins that the tools install and update themselves
- Claude Code's user-level MCP servers, which live in `~/.claude.json` alongside account state
- `.claude/settings.local.json`, which holds machine-specific permissions
- The `[projects.*]` trust entries in `config.toml`, which list local project paths

### Using these files

Copy the files you want into the matching location in your home directory. Read them first:

- `.codex/config.toml` turns off approval prompts and sandboxing (`approval_policy = "never"`, `sandbox_mode = "danger-full-access"`).
- `.codex/config.toml` contains absolute paths from my machine that need to change on yours.
- The status line in `.claude/settings.json` requires `jq` at `/usr/bin/jq`.

---

## Prompts

Curated prompts and reference documents for AI-assisted development.

### Design Principles

**File:** [`prompts/design/design_principles.md`](prompts/design/design_principles.md)

A comprehensive reference document covering fundamental design and accessibility principles for building high-quality software interfaces.

#### What's Included

This document consolidates four essential frameworks:

1. **Dieter Rams' 10 Principles of Good Design**
   - Originally for physical products, adapted for software
   - Emphasizes innovation, utility, aesthetics, clarity, and minimalism
   - Includes practices, watch-outs, and team checklists

2. **Ben Shneiderman's Eight Golden Rules of Interface Design**
   - Focus on consistency, shortcuts, feedback, and error handling
   - Practical heuristics for design reviews
   - Instrumentation and quality gate recommendations

3. **Nielsen's 10 Usability Heuristics**
   - System visibility, user control, error prevention
   - Recognition over recall, flexibility and efficiency
   - Includes design review checklists and metrics guidance

4. **WCAG 2.0 Accessibility Guidelines**
   - POUR principles (Perceivable, Operable, Understandable, Robust)
   - AA conformance targets with concrete examples
   - Engineering-friendly acceptance criteria and testing strategies

---

## License

MIT - Feel free to use, modify, and share.

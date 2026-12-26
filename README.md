# /run_multi for Claude Code

A manually invoked multi-agent workflow with six roles:

- **Maya** — lead, product, orchestrator. She is the main Claude Code session
  running the skill, not a subagent.
- **Alex** — architecture, backend, systems, minimalism.
- **Paige** — product design and UX.
- **Bob** — builder and only production-code writer by default.
- **Selina** — adversarial reviewer, challenger, and security auditor.
- **Vera** — verifier and QA.

Maya activates only the specialists a task needs. She does not run all five
subagents on every prompt.

## Install for all your projects

From this folder:

```bash
./install.sh
```

That copies:

- `.claude/skills/run_multi/` to `~/.claude/skills/run_multi/`
- `.claude/agents/run-multi-*.md` to `~/.claude/agents/`

Existing files with the same names are backed up with a timestamp before they
are replaced.

Restart Claude Code if `/run_multi` does not appear, then try:

```text
/run_multi Build a settings page with email preferences
/run_multi --ui Redesign the dashboard empty state
/run_multi --bug The export button downloads an empty CSV
/run_multi --security Add team invitations
/run_multi --answer Should this use Postgres or SQLite?
/run_multi --plan-only Add realtime collaboration
/run_multi --quick Rename the Save button to Publish
```

## Install in one project

Copy the `.claude` folder contents into the project's `.claude` folder:

```bash
mkdir -p /path/to/project/.claude/skills /path/to/project/.claude/agents
cp -R .claude/skills/run_multi /path/to/project/.claude/skills/
cp .claude/agents/run-multi-*.md /path/to/project/.claude/agents/
```

Commit those files if you want teammates to use the same workflow.

## Modes

- `--quick` — smallest useful team.
- `--full` — full relevant pipeline with structured artifacts.
- `--ui` — Paige designs before implementation and critiques afterward.
- `--bug` — Vera reproduces before Bob fixes.
- `--security` — Selina gates the plan and final diff.
- `--research` — parallel investigation and synthesis, no code unless asked.
- `--answer` — answer or decide without editing code.
- `--plan-only` — plan/spec only, no implementation.

## Design decisions

- **One writer by default.** Bob edits production code; Vera may edit tests.
  Alex, Paige, and Selina are read-only.
- **Parallel reading, serial decisions.** Exploration and review can fan out;
  scope, architecture, APIs, and user flow are settled before implementation.
- **Contracts over personalities.** Each agent has owned scope, forbidden
  actions, required output, and a definition of done.
- **Verification is a separate job.** Vera proves behavior instead of trusting
  Bob's report.
- **Docs are artifacts, not an agent.** Maya updates project docs from the
  brief, spec, diff, review, and evidence when needed.

## Files

```text
.claude/
  skills/
    run_multi/
      SKILL.md
      references/
        contracts.md
        design-rules.md
  agents/
    run-multi-alex.md
    run-multi-paige.md
    run-multi-bob.md
    run-multi-selina.md
    run-multi-vera.md
install.sh
tests/validate.py
```

## Validate the package

```bash
python3 tests/validate.py
```

## Customize

- Change models or effort in each agent's frontmatter.
- Edit Paige's embedded design rules or
  `.claude/skills/run_multi/references/design-rules.md`.
- Rename agents only if you also update every reference in `SKILL.md`.
- Keep descriptions short; Claude Code loads subagent descriptions into context
  to decide when to delegate.
# run_multi

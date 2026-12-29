# /run_multi for Claude Code

`/run_multi` is a manually invoked multi-agent workflow for Claude Code. One
lead agent, **Maya**, routes work to five specialists only when the task needs
them:

- **Maya** — lead, product, orchestrator. She is the main Claude Code session
  running the skill, not a subagent.
- **Alex** — architecture, backend, systems, minimalism.
- **Paige** — product design and UX.
- **Bob** — builder and only production-code writer by default.
- **Selina** — adversarial reviewer, challenger, and security auditor.
- **Vera** — verifier and QA.

The point is not to run six agents on every prompt. Maya triages the task,
activates the smallest useful team, reconciles their work, and requires
evidence before calling anything done.

## Requirements

- Claude Code installed and signed in
- macOS, Linux, or WSL for `install.sh`
- Git, if installing from GitHub

Check Claude Code is available:

```bash
claude --version
```

## Install

### Option 1: Install from GitHub for all projects

Clone the repository, then run the installer:

```bash
git clone https://github.com/AidenQian08/run_multi.git
cd run_multi
./install.sh
```

The installer copies:

- `.claude/skills/run_multi/` to `~/.claude/skills/run_multi/`
- `.claude/agents/run-multi-*.md` to `~/.claude/agents/`

If files with the same names already exist, the installer backs them up with a
timestamp before replacing them.

### Option 2: Install from a downloaded zip

1. Download and unzip `run-multi.zip`.
2. Open a terminal in the unzipped `run-multi` folder.
3. Run:

```bash
./install.sh
```

### Option 3: Manual personal install

From the repository folder:

```bash
mkdir -p ~/.claude/skills ~/.claude/agents
cp -R .claude/skills/run_multi ~/.claude/skills/
cp .claude/agents/run-multi-*.md ~/.claude/agents/
```

This makes `/run_multi` available in all your Claude Code projects on that
machine.

### Option 4: Install in one project only

From the repository folder, replace `/path/to/project` with your project path:

```bash
mkdir -p /path/to/project/.claude/skills /path/to/project/.claude/agents
cp -R .claude/skills/run_multi /path/to/project/.claude/skills/
cp .claude/agents/run-multi-*.md /path/to/project/.claude/agents/
```

Commit the copied `.claude` files if you want teammates to use the same
workflow in that repository.

## Verify the installation

1. Start Claude Code in any project:

   ```bash
   claude
   ```

2. Type `/run_multi` and confirm it appears in the command menu.
3. Run a small test:

   ```text
   /run_multi --quick Say hello and name the team
   ```

If `/run_multi` does not appear, quit and restart Claude Code, then check that
these paths exist:

```bash
ls ~/.claude/skills/run_multi/SKILL.md
ls ~/.claude/agents/run-multi-*.md
```

For a project install, check the same paths under that project's `.claude`
folder instead.

## Usage

```text
/run_multi Build a settings page with email preferences
/run_multi --ui Redesign the dashboard empty state
/run_multi --bug The export button downloads an empty CSV
/run_multi --security Add team invitations
/run_multi --research Compare Postgres and SQLite for this app
/run_multi --answer Should this use Postgres or SQLite?
/run_multi --plan-only Add realtime collaboration
/run_multi --quick Rename the Save button to Publish
```

## Modes

- `--quick` — smallest useful team.
- `--full` — full relevant pipeline with structured artifacts.
- `--ui` — Paige designs before implementation and critiques afterward.
- `--bug` — Vera reproduces before Bob fixes.
- `--security` — Selina gates the plan and final diff.
- `--research` — parallel investigation and synthesis, no code unless asked.
- `--answer` — answer or decide without editing code.
- `--plan-only` — plan/spec only, no implementation.

## How it works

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

Typical feature flow:

```text
Maya brief
  -> Alex spec (+ Paige design for UI work)
  -> Bob implements
  -> Vera verifies + Selina reviews (+ Paige critiques UI)
  -> Bob fixes blockers
  -> Vera re-verifies
  -> Maya final report
```

## Update

If you installed from a Git clone:

```bash
cd run_multi
git pull
./install.sh
```

Restart Claude Code if the updated skill or agents do not load immediately.

## Uninstall

Remove the personal install:

```bash
rm -rf ~/.claude/skills/run_multi
rm ~/.claude/agents/run-multi-*.md
```

For a project install, remove the same paths from that project's `.claude`
folder.

## Repository structure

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
PUBLISHING.md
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

## Publishing

Maintainers: see [PUBLISHING.md](PUBLISHING.md) for step-by-step GitHub
publishing instructions.

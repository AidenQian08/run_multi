#!/usr/bin/env python3
"""Validate the /run_multi package structure and frontmatter."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".claude" / "skills" / "run_multi" / "SKILL.md"
AGENTS_DIR = ROOT / ".claude" / "agents"
EXPECTED_AGENTS = {
    "run-multi-alex",
    "run-multi-paige",
    "run-multi-bob",
    "run-multi-selina",
    "run-multi-vera",
}
READ_ONLY_AGENTS = {"run-multi-alex", "run-multi-paige", "run-multi-selina"}


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise AssertionError(f"{path}: frontmatter must start on the first line")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise AssertionError(f"{path}: missing closing frontmatter marker")
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            raise AssertionError(f"{path}: invalid frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip()
    if "\t" in text:
        raise AssertionError(f"{path}: tabs are not allowed")
    return fields


def main() -> int:
    errors: list[str] = []

    try:
        skill_fields = frontmatter(SKILL)
        if skill_fields.get("name") != "run_multi":
            errors.append("SKILL.md: name must be run_multi")
        if skill_fields.get("disable-model-invocation") != "true":
            errors.append("SKILL.md: disable-model-invocation must be true")
        if not skill_fields.get("description"):
            errors.append("SKILL.md: description is required")
        if "$ARGUMENTS" not in SKILL.read_text(encoding="utf-8"):
            errors.append("SKILL.md: must include $ARGUMENTS")
    except Exception as exc:  # noqa: BLE001 - report validation failures together
        errors.append(str(exc))

    skill_text = SKILL.read_text(encoding="utf-8") if SKILL.exists() else ""
    found_agents: set[str] = set()

    for path in sorted(AGENTS_DIR.glob("run-multi-*.md")):
        try:
            fields = frontmatter(path)
        except Exception as exc:  # noqa: BLE001
            errors.append(str(exc))
            continue

        name = fields.get("name", "")
        found_agents.add(name)
        if name != path.stem:
            errors.append(f"{path.name}: name {name!r} must match filename")
        if not fields.get("description"):
            errors.append(f"{path.name}: description is required")
        if len(fields.get("description", "")) > 400:
            errors.append(f"{path.name}: description should stay under 400 chars")
        if name not in skill_text:
            errors.append(f"SKILL.md: does not reference {name}")
        if name in READ_ONLY_AGENTS:
            tools = fields.get("tools", "")
            if re.search(r"\b(Edit|Write|NotebookEdit)\b", tools):
                errors.append(f"{path.name}: read-only agent lists a write tool")
            if "Edit" not in fields.get("disallowedTools", ""):
                errors.append(f"{path.name}: read-only agent must disallow Edit")

    missing = EXPECTED_AGENTS - found_agents
    extra = found_agents - EXPECTED_AGENTS
    if missing:
        errors.append(f"Missing agents: {sorted(missing)}")
    if extra:
        errors.append(f"Unexpected agents: {sorted(extra)}")

    for required in [
        ROOT / "README.md",
        ROOT / "PUBLISHING.md",
        ROOT / ".gitignore",
        ROOT / "install.sh",
        ROOT / ".claude/skills/run_multi/references/contracts.md",
        ROOT / ".claude/skills/run_multi/references/design-rules.md",
    ]:
        if not required.exists():
            errors.append(f"Missing required file: {required.relative_to(ROOT)}")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Validation passed: skill, 5 subagents, references, README, installer.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

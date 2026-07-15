---
name: checking-java-syntax-style
description: Use when creating, editing, or reviewing Java code in InventoryFlow and a Java syntax, compile, coding-style, or CI-constraint check is needed. Reuses the vendored Alibaba Java Development Manual Codex skills and runs project Java and CI verification gates.
---

# Checking Java Syntax, Style, And CI Constraints

Use this skill before completing Java implementation work, reviewing Java
changes, or changing CI workflow files.

This skill is a project router. The authoritative coding standard is the
vendored Alibaba Java Development Manual skill set under
`.agents/skills/common/java-*`.

## Workflow

1. Read `docs/engineering/technical-guidelines.md` and `docs/engineering/verification.md`.
2. For business code, also read the relevant domain skill and domain docs from `AGENTS.md`.
3. Read the matching vendored Alibaba Java skills for the change:

```text
.agents/skills/common/java-coding-standards/SKILL.md
.agents/skills/common/java-design-standards/SKILL.md
.agents/skills/common/java-exception-logging/SKILL.md
.agents/skills/common/java-mysql-database/SKILL.md
.agents/skills/common/java-project-structure/SKILL.md
.agents/skills/common/java-security-standards/SKILL.md
.agents/skills/common/java-unit-testing/SKILL.md
```

4. Run the deterministic Java checker:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/java-syntax-style-agent.ps1 -Staged
```

5. If an app build exists, run compile verification:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/java-syntax-style-agent.ps1 -Compile
```

6. Run CI workflow constraints when `.github/workflows/*.yml` or `.yaml` files
   are changed:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/ci-constraints-agent.ps1 -Staged
```

7. Fix failures before committing. Treat checker failures as blocking. For rules
   that require judgment, cite the relevant vendored Alibaba skill in review notes.

## Automation Scope

The script is only an automated gate. It does not replace the full Alibaba
manual. It automates rules that are reliable to detect without a full Java AST:

- UpperCamelCase type names.
- lowerCamelCase method names.
- UPPER_SNAKE_CASE `static final` constants.
- Lowercase dot-separated package names.
- `Type[] name` array style.
- No `is` prefix on POJO boolean fields.
- No `System.out` or `System.err` in production code.
- No tab indentation, long lines, or discouraged terminology.

The CI constraint script checks changed GitHub Actions workflows for project
release-safety and security constraints:

- workflow has `name`, `on`, and `permissions` declarations;
- no `permissions: write-all`;
- no `pull_request_target` without explicit harness approval;
- no workflow command pushes directly to `main` or `master`;
- no Codex approval/sandbox bypass flag;
- no obvious inline secrets.

# Verification

- `python ... quick_validate.py .agents\skills\common\checking-java-syntax-style`
  - Exit code: 0
  - Key output: `Skill is valid!`
- `$env:PYTHONUTF8='1'; quick_validate.py .agents\skills\common\java-*`
  - Exit code: 0
  - Key output: all seven vendored Java skills valid.
- `powershell ... java-syntax-style-agent.ps1 -Compile`
  - Exit code: 0
  - Key output: no changed Java files; compile skipped because no app Maven or Gradle project exists yet.
- `powershell ... inventoryflow-checks.ps1 -Mode syntax`
  - Exit code: 0
- `powershell ... inventoryflow-checks.ps1 -Mode security`
  - Exit code: 0
- `powershell ... inventoryflow-checks.ps1 -Mode functional`
  - Exit code: 0
- Negative scenario: temporary `bad.java` produced 10 style findings including package, type, method, constant, array style, tab indentation, and `System.out`.

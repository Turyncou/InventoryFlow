param(
    [switch]$Staged,
    [switch]$Compile
)

$ErrorActionPreference = "Stop"
if (Get-Variable -Name PSNativeCommandUseErrorActionPreference -ErrorAction SilentlyContinue) {
    $PSNativeCommandUseErrorActionPreference = $false
}

function Write-Agent {
    param([string]$Message)
    Write-Host "[InventoryFlow Java agent] $Message"
}

function Get-RepoRoot {
    $root = git rev-parse --show-toplevel 2>$null
    if (-not $root) {
        throw "Not inside a Git repository."
    }
    return (Resolve-Path $root).Path
}

function Get-JavaFiles {
    param([switch]$Staged)
    if ($Staged) {
        $files = @(cmd.exe /d /c "git diff --cached --name-only --diff-filter=ACMRT 2>nul")
    } else {
        $files = @(cmd.exe /d /c "git diff --name-only --diff-filter=ACMRT 2>nul"; cmd.exe /d /c "git ls-files --others --exclude-standard 2>nul")
    }
    return @($files | Where-Object { $_ -like "*.java" -and (Test-Path -LiteralPath $_) })
}

function Add-Finding {
    param(
        [System.Collections.Generic.List[string]]$Findings,
        [string]$File,
        [int]$Line,
        [string]$Message
    )
    $Findings.Add("${File}:${Line}: $Message") | Out-Null
}

function Test-JavaStyle {
    param([string[]]$Files)
    $findings = [System.Collections.Generic.List[string]]::new()
    $upperCamel = '^[A-Z][A-Za-z0-9]*$'
    $lowerCamel = '^[a-z][A-Za-z0-9]*$'
    $constantName = '^[A-Z][A-Z0-9_]*$'

    foreach ($file in $Files) {
        $lines = @(Get-Content -LiteralPath $file)
        $text = ($lines -join "`n")
        $typeNames = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::Ordinal)
        [regex]::Matches($text, '\b(class|interface|enum|record)\s+([A-Za-z_$][A-Za-z0-9_$]*)') |
            ForEach-Object { $typeNames.Add($_.Groups[2].Value) | Out-Null }

        for ($i = 0; $i -lt $lines.Count; $i++) {
            $lineNo = $i + 1
            $line = $lines[$i]
            if ($line -match "`t") {
                Add-Finding $findings $file $lineNo "Use spaces instead of tab indentation."
            }
            if ($line.Length -gt 120) {
                Add-Finding $findings $file $lineNo "Line exceeds 120 characters."
            }
            if ($line -match '\b(blackList|whiteList|slave)\b') {
                Add-Finding $findings $file $lineNo "Use neutral terminology such as blockList, allowList, or secondary."
            }
            if ($file -match '(^|/)src/main/java/' -and $line -match '\bSystem\.(out|err)\.print') {
                Add-Finding $findings $file $lineNo "Do not use System.out/System.err in production code; use a logger."
            }
            if ($line -match '\b[A-Za-z_$][A-Za-z0-9_$]*\s+\w+\s*\[\s*\]') {
                Add-Finding $findings $file $lineNo "Use Java array style Type[] name, not Type name[]."
            }
            if ($line -match '^\s*(private|protected|public)?\s*(static\s+)?final\s+[\w<>\[\], ?]+\s+([A-Za-z_$][A-Za-z0-9_$]*)\b') {
                $name = $Matches[3]
                if ($line -match '\bstatic\s+final\b' -and $name -cnotmatch $constantName) {
                    Add-Finding $findings $file $lineNo "Static final constants must use UPPER_SNAKE_CASE: $name"
                }
            }
            if ($line -match '^\s*(private|protected|public)?\s*(Boolean|boolean)\s+(is[A-Z][A-Za-z0-9_]*)\b') {
                Add-Finding $findings $file $lineNo "POJO boolean fields must not use the is prefix: $($Matches[3])"
            }
            if ($line -match '^\s*(public|protected|private)?\s*[\w<>\[\], ?]+\s+([A-Za-z_$][A-Za-z0-9_$]*)\s*\([^;]*\)\s*(throws\s+[\w., ]+)?\s*\{') {
                $method = $Matches[2]
                if ($typeNames.Contains($method)) {
                    continue
                }
                if ($method -notin @("if", "for", "while", "switch", "catch") -and $method -cnotmatch $lowerCamel) {
                    Add-Finding $findings $file $lineNo "Method names must use lowerCamelCase: $method"
                }
            }
        }

        if ($text -match '(?m)^\s*package\s+([^;]+);') {
            $packageName = $Matches[1].Trim()
            if ($packageName -cnotmatch '^[a-z][a-z0-9]*(\.[a-z][a-z0-9]*)*$') {
                Add-Finding $findings $file 1 "Package names must be lowercase singular words separated by dots: $packageName"
            }
        }

        foreach ($typeName in $typeNames) {
            if ($typeName -cnotmatch $upperCamel) {
                Add-Finding $findings $file 1 "Type names must use UpperCamelCase: $typeName"
            }
        }
    }

    if ($findings.Count -gt 0) {
        Write-Agent "Alibaba-style Java checks found $($findings.Count) issue(s):"
        $findings | Select-Object -First 80 | ForEach-Object { Write-Host "  $_" }
        if ($findings.Count -gt 80) {
            Write-Host "  ... $($findings.Count - 80) more issue(s)"
        }
        exit 1
    }

    Write-Agent "Alibaba-style Java checks passed for $($Files.Count) file(s)."
}

function Invoke-JavaCompile {
    if (Test-Path -LiteralPath "app/mvnw.cmd") {
        Push-Location app
        try {
            Write-Agent "Running .\mvnw.cmd -q -DskipTests compile"
            .\mvnw.cmd -q -DskipTests compile
        } finally {
            Pop-Location
        }
        return
    }
    if (Test-Path -LiteralPath "app/pom.xml") {
        Push-Location app
        try {
            Write-Agent "Running mvn -q -DskipTests compile"
            mvn -q -DskipTests compile
        } finally {
            Pop-Location
        }
        return
    }
    if (Test-Path -LiteralPath "app/gradlew.bat") {
        Push-Location app
        try {
            Write-Agent "Running .\gradlew.bat compileJava"
            .\gradlew.bat compileJava
        } finally {
            Pop-Location
        }
        return
    }
    Write-Agent "Compile check skipped: no Maven or Gradle app project found."
}

try {
    $repoRoot = Get-RepoRoot
    Set-Location $repoRoot
    $javaFiles = Get-JavaFiles -Staged:$Staged

    if ($javaFiles.Count -eq 0) {
        Write-Agent "Static Java check skipped: no changed Java files."
    } else {
        Test-JavaStyle $javaFiles
    }

    if ($Compile) {
        Invoke-JavaCompile
    }
} catch {
    Write-Host "[InventoryFlow Java agent] checks failed: $($_.Exception.Message)"
    exit 1
}

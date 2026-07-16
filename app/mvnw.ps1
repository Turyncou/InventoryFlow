param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]] $MavenArgs
)

$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
$mavenVersion = "3.9.11"
$mavenSha512 = "03e2d65d4483a3396980629f260e25cac0d8b6f7f2791e4dc20bc83f9514db8d0f05b0479e699a5f34679250c49c8e52e961262ded468a20de0be254d8207076"
$cacheRoot = Join-Path $repoRoot ".mvn-cache"
$mavenHome = Join-Path $cacheRoot "apache-maven-$mavenVersion"
$mavenBin = Join-Path $mavenHome "bin\mvn.cmd"
$settingsPath = Join-Path $cacheRoot "settings.xml"

$javaHomeLine = (& java -XshowSettings:properties -version 2>&1 |
    Select-String -Pattern "^\s*java.home\s*=\s*(.+)$" |
    Select-Object -First 1)
if ($javaHomeLine -and $javaHomeLine.Matches.Count -gt 0) {
    $detectedJavaHome = $javaHomeLine.Matches[0].Groups[1].Value.Trim()
    if (Test-Path (Join-Path $detectedJavaHome "bin\java.exe")) {
        $env:JAVA_HOME = $detectedJavaHome
        $env:Path = (Join-Path $detectedJavaHome "bin") + [IO.Path]::PathSeparator + $env:Path
    }
}

if (-not (Test-Path $mavenBin)) {
    New-Item -ItemType Directory -Force -Path $cacheRoot | Out-Null
    $zipPath = Join-Path $cacheRoot "apache-maven-$mavenVersion-bin.zip"
    $url = "https://archive.apache.org/dist/maven/maven-3/$mavenVersion/binaries/apache-maven-$mavenVersion-bin.zip"

    if (-not (Test-Path $zipPath)) {
        Write-Host "[InventoryFlow Maven] Downloading Apache Maven $mavenVersion"
        Invoke-WebRequest -Uri $url -OutFile $zipPath
    }

    $actualSha512 = (Get-FileHash -Path $zipPath -Algorithm SHA512).Hash.ToLowerInvariant()
    if ($actualSha512 -ne $mavenSha512) {
        Remove-Item -Path $zipPath -Force
        throw "Apache Maven $mavenVersion archive checksum mismatch. Deleted $zipPath."
    }

    Write-Host "[InventoryFlow Maven] Extracting Apache Maven $mavenVersion"
    Expand-Archive -Path $zipPath -DestinationPath $cacheRoot -Force
}

if (-not (Test-Path $settingsPath)) {
    @"
<settings xmlns="http://maven.apache.org/SETTINGS/1.2.0"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:schemaLocation="http://maven.apache.org/SETTINGS/1.2.0 https://maven.apache.org/xsd/settings-1.2.0.xsd">
  <mirrors>
    <mirror>
      <id>aliyun-public</id>
      <mirrorOf>central</mirrorOf>
      <name>Aliyun Maven Public Repository</name>
      <url>https://maven.aliyun.com/repository/public</url>
    </mirror>
  </mirrors>
</settings>
"@ | Set-Content -Path $settingsPath -Encoding UTF8
}

Push-Location $PSScriptRoot
try {
    & $mavenBin --settings $settingsPath @MavenArgs
    exit $LASTEXITCODE
}
finally {
    Pop-Location
}

# Single-command Windows PowerShell installer for sdlc-autopilot.
# Usage (run at root of any project):
#   irm https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.ps1 | iex

param(
    [switch]$Global,
    [switch]$Uninstall
)

$ErrorActionPreference = "Stop"
$RepoUrl = if ($env:SDLC_AUTOPILOT_REPO) { $env:SDLC_AUTOPILOT_REPO } else { "https://github.com/radixdt3522-Akash-Singh/sdlc-autopilot.git" }
$Branch = if ($env:SDLC_AUTOPILOT_BRANCH) { $env:SDLC_AUTOPILOT_BRANCH } else { "main" }
$SkillName = "sdlc-autopilot"

$BaseRoot = if ($Global) { $HOME } else { (Get-Location).Path }
$PrimaryDir = Join-Path $BaseRoot ".claude\skills\$SkillName"

$TargetDirs = @(
    (Join-Path $BaseRoot ".agent\skills\$SkillName"),
    (Join-Path $BaseRoot ".gemini\skills\$SkillName"),
    (Join-Path $BaseRoot ".codex\skills\$SkillName"),
    (Join-Path $BaseRoot ".cursor\skills\$SkillName")
)
if ($Global) {
    $TargetDirs += (Join-Path $BaseRoot ".gemini\config\skills\$SkillName")
}

if ($Uninstall) {
    Write-Host "==> Uninstalling $SkillName from $BaseRoot"
    @($PrimaryDir) + $TargetDirs | ForEach-Object {
        if (Test-Path $_) { Remove-Item -Recurse -Force $_ }
    }
    Write-Host "==> Uninstalled $SkillName"
    exit 0
}

$TmpDir = Join-Path ([System.IO.Path]::GetTempPath()) ("sdlc-autopilot-" + [System.Guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $TmpDir | Out-Null

try {
    Write-Host "==> Installing $SkillName into $BaseRoot"
    if (Get-Command git -ErrorAction SilentlyContinue) {
        git clone --depth 1 --branch $Branch $RepoUrl (Join-Path $TmpDir "repo") | Out-Null
        $SrcSkillDir = Join-Path $TmpDir "repo\.claude\skills\$SkillName"
    } else {
        $ZipPath = Join-Path $TmpDir "repo.zip"
        $ZipUrl = ($RepoUrl -replace '\.git$', '') + "/archive/refs/heads/$Branch.zip"
        Invoke-WebRequest -Uri $ZipUrl -OutFile $ZipPath
        Expand-Archive -Path $ZipPath -DestinationPath $TmpDir -Force
        $SrcSkillDir = (Get-ChildItem -Path $TmpDir -Directory -Recurse -Filter $SkillName | Select-Object -First 1).FullName
    }

    if (-not (Test-Path $SrcSkillDir)) {
        throw "Could not locate $SkillName in downloaded archive."
    }

    New-Item -ItemType Directory -Path (Split-Path $PrimaryDir -Parent) -Force | Out-Null
    if (Test-Path $PrimaryDir) { Remove-Item -Recurse -Force $PrimaryDir }
    Copy-Item -Recurse -Force $SrcSkillDir $PrimaryDir

    foreach ($Target in $TargetDirs) {
        New-Item -ItemType Directory -Path (Split-Path $Target -Parent) -Force | Out-Null
        if (Test-Path $Target) { Remove-Item -Recurse -Force $Target }
        Copy-Item -Recurse -Force $PrimaryDir $Target
    }

    Write-Host "==> Installed $SkillName successfully!"
    Write-Host "    Primary: $PrimaryDir"
    Write-Host "    Copied for: Claude Code, Antigravity, Gemini CLI, Codex, Cursor"
}
finally {
    if (Test-Path $TmpDir) { Remove-Item -Recurse -Force $TmpDir }
}

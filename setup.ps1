[CmdletBinding()]
param(
    [string]$VaultPath = "",
    [switch]$WithExternal,
    [switch]$DryRun,
    [switch]$IncludeClaude,
    [switch]$IncludeOpenCode
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$HomeDir = $HOME

$Skills = @(
    "anydoc",
    "distilling-session",
    "enterprise-review-docs",
    "enterprise-write-docs",
    "larp-worklog",
    "mermaid-cli",
    "office-docs",
    "review-docs",
    "windows-mcp",
    "write-docs"
)

$ExternalSkills = @(
    "obsidianmd/obsidian-skills@obsidian-markdown",
    "vercel-labs/skills@find-skills",
    "mattpocock/skills@grill-me",
    "mattpocock/skills@grill-with-docs",
    "mattpocock/skills@handoff"
)

function Step([string]$Msg) {
    if ($DryRun) { Write-Host "[DRY-RUN] $Msg" } else { Write-Host "[SETUP]   $Msg" }
}

function Remove-PathSafe([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path)) { return }
    $item = Get-Item -LiteralPath $Path -Force
    if (($item.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
        # Safe on Windows PowerShell 5.1: remove only the junction/symlink, never recurse into target
        [System.IO.Directory]::Delete($Path)
    } else {
        Remove-Item -LiteralPath $Path -Recurse -Force
    }
}

function Ensure-AgyLink([string]$Src, [string]$AgyDst) {
    Step "Link skill $(Split-Path -Leaf $Src) -> $AgyDst"
    if (-not $DryRun) {
        Remove-PathSafe $AgyDst
        try {
            New-Item -ItemType Junction -Path $AgyDst -Target $Src | Out-Null
        } catch {
            Copy-Item -LiteralPath $Src -Destination $AgyDst -Recurse -Force
        }
    }
}

function Copy-RuleSet([string]$TargetDir, [string]$RulesFileName = "AGENTS.md") {
    Step "Install $RulesFileName + WRITING.md -> $TargetDir"
    if (-not $DryRun) {
        New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
        Copy-Item -LiteralPath (Join-Path $RepoRoot "AGENTS.md") -Destination (Join-Path $TargetDir $RulesFileName) -Force
        Copy-Item -LiteralPath (Join-Path $RepoRoot "WRITING.md") -Destination (Join-Path $TargetDir "WRITING.md") -Force
    }
}

# 1. Global rule files
Copy-RuleSet (Join-Path $HomeDir ".gemini\config")
Copy-RuleSet (Join-Path $HomeDir ".codex")
if ($IncludeOpenCode -or (Test-Path -LiteralPath (Join-Path $HomeDir ".config\opencode"))) {
    Copy-RuleSet (Join-Path $HomeDir ".config\opencode")
}
if ($IncludeClaude -or (Test-Path -LiteralPath (Join-Path $HomeDir ".claude"))) {
    Copy-RuleSet (Join-Path $HomeDir ".claude") "CLAUDE.md"
}

# 2. Custom skills -> ~/.agents/skills + junctions in ~/.gemini/config/skills
$AgentsSkills = Join-Path $HomeDir ".agents\skills"
$AgySkills = Join-Path $HomeDir ".gemini\config\skills"
if (-not $DryRun) {
    New-Item -ItemType Directory -Path $AgentsSkills -Force | Out-Null
    New-Item -ItemType Directory -Path $AgySkills -Force | Out-Null
}
foreach ($s in $Skills) {
    $src = Join-Path $RepoRoot $s
    $dst = Join-Path $AgentsSkills $s
    $agyDst = Join-Path $AgySkills $s
    # Remove junction BEFORE updating $dst so PS 5.1 never traverses into $dst
    if (-not $DryRun) { Remove-PathSafe $agyDst }
    Step "Copy skill $s -> $dst"
    if (-not $DryRun) {
        Remove-PathSafe $dst
        Copy-Item -LiteralPath $src -Destination $dst -Recurse -Force
    }
    Ensure-AgyLink $dst $agyDst
}

# 3. Persistent OBSIDIAN_VAULT_PATH
if ($VaultPath -ne "") {
    Step "Set User env var OBSIDIAN_VAULT_PATH=$VaultPath"
    if (-not $DryRun) {
        [Environment]::SetEnvironmentVariable("OBSIDIAN_VAULT_PATH", $VaultPath, "User")
    }
}

# 4. Optional external companion skills (plus AGY link if missing)
if ($WithExternal) {
    foreach ($pkg in $ExternalSkills) {
        Step "npx --yes skills add $pkg -g -y"
        if (-not $DryRun) {
            & npx --yes skills add $pkg -g -y
        }
        $skillName = ($pkg -split '@')[-1]
        $extSrc = Join-Path $AgentsSkills $skillName
        $extAgyDst = Join-Path $AgySkills $skillName
        if ($DryRun) {
            Step "Ensure AGY link for external skill $skillName -> $extAgyDst"
        } elseif ((Test-Path -LiteralPath $extSrc) -and -not (Test-Path -LiteralPath $extAgyDst)) {
            Ensure-AgyLink $extSrc $extAgyDst
        }
    }
}

Write-Host ""
Write-Host "Done. Next steps on a new machine:"
Write-Host "  - Restart terminal/agent so OBSIDIAN_VAULT_PATH takes effect."
Write-Host "  - Install optional CLIs: uv, rtk, codegraph, @mermaid-js/mermaid-cli (mmdc), firecrawl-anydoc, windows-mcp."
Write-Host "  - See docs/setup.md for recommended plugins and mcp_config.json."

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
    Step "Copy skill $s -> $dst"
    if (-not $DryRun) {
        if (Test-Path -LiteralPath $dst) { Remove-Item -LiteralPath $dst -Recurse -Force }
        Copy-Item -LiteralPath $src -Destination $dst -Recurse -Force
    }
    Step "Link skill $s -> $agyDst"
    if (-not $DryRun) {
        if (Test-Path -LiteralPath $agyDst) { Remove-Item -LiteralPath $agyDst -Recurse -Force }
        try {
            New-Item -ItemType Junction -Path $agyDst -Target $dst | Out-Null
        } catch {
            Copy-Item -LiteralPath $dst -Destination $agyDst -Recurse -Force
        }
    }
}

# 3. Persistent OBSIDIAN_VAULT_PATH
if ($VaultPath -ne "") {
    Step "Set User env var OBSIDIAN_VAULT_PATH=$VaultPath"
    if (-not $DryRun) {
        [Environment]::SetEnvironmentVariable("OBSIDIAN_VAULT_PATH", $VaultPath, "User")
    }
}

# 4. Optional external companion skills
if ($WithExternal) {
    foreach ($pkg in $ExternalSkills) {
        Step "npx --yes skills add $pkg -g -y"
        if (-not $DryRun) {
            & npx --yes skills add $pkg -g -y
        }
    }
}

Write-Host ""
Write-Host "Done. Next steps on a new machine:"
Write-Host "  - Restart terminal/agent so OBSIDIAN_VAULT_PATH takes effect."
Write-Host "  - Install optional CLIs: uv, rtk, codegraph, @mermaid-js/mermaid-cli (mmdc), firecrawl-anydoc, windows-mcp."
Write-Host "  - See README.md for recommended plugins and mcp_config.json."

#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VAULT_PATH=""
WITH_EXTERNAL=0
DRY_RUN=0
INCLUDE_CLAUDE=0
INCLUDE_OPENCODE=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --vault-path) VAULT_PATH="${2:?missing value for --vault-path}"; shift 2 ;;
    --with-external) WITH_EXTERNAL=1; shift ;;
    --dry-run) DRY_RUN=1; shift ;;
    --include-claude) INCLUDE_CLAUDE=1; shift ;;
    --include-opencode) INCLUDE_OPENCODE=1; shift ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

# Note: windows-mcp is Windows-only and excluded on macOS/Linux
SKILLS=(
  anydoc
  distilling-session
  enterprise-review-docs
  enterprise-write-docs
  larp-worklog
  mermaid-cli
  office-docs
  review-docs
  write-docs
)

EXTERNAL_SKILLS=(
  "obsidianmd/obsidian-skills@obsidian-markdown"
  "vercel-labs/skills@find-skills"
  "mattpocock/skills@grill-me"
  "mattpocock/skills@grill-with-docs"
  "mattpocock/skills@handoff"
)

log() {
  if [[ "$DRY_RUN" -eq 1 ]]; then echo "[DRY-RUN] $*"; else echo "[SETUP]   $*"; fi
}

copy_rules() {
  local target_dir="$1"
  local rules_name="${2:-AGENTS.md}"
  log "Install $rules_name + WRITING.md -> $target_dir"
  if [[ "$DRY_RUN" -eq 0 ]]; then
    mkdir -p "$target_dir"
    cp -f "$REPO_ROOT/AGENTS.md" "$target_dir/$rules_name"
    cp -f "$REPO_ROOT/WRITING.md" "$target_dir/WRITING.md"
  fi
}

copy_rules "$HOME/.gemini/config"
copy_rules "$HOME/.codex"
if [[ "$INCLUDE_OPENCODE" -eq 1 || -d "$HOME/.config/opencode" ]]; then
  copy_rules "$HOME/.config/opencode"
fi
if [[ "$INCLUDE_CLAUDE" -eq 1 || -d "$HOME/.claude" ]]; then
  copy_rules "$HOME/.claude" "CLAUDE.md"
fi

AGENTS_SKILLS="$HOME/.agents/skills"
AGY_SKILLS="$HOME/.gemini/config/skills"
[[ "$DRY_RUN" -eq 0 ]] && mkdir -p "$AGENTS_SKILLS" "$AGY_SKILLS"

for s in "${SKILLS[@]}"; do
  log "Copy skill $s -> $AGENTS_SKILLS/$s"
  log "Link skill $s -> $AGY_SKILLS/$s"
  if [[ "$DRY_RUN" -eq 0 ]]; then
    rm -rf "$AGY_SKILLS/$s" "$AGENTS_SKILLS/$s"
    cp -R "$REPO_ROOT/$s" "$AGENTS_SKILLS/$s"
    ln -s "$AGENTS_SKILLS/$s" "$AGY_SKILLS/$s"
  fi
done

if [[ -n "$VAULT_PATH" ]]; then
  RC_FILE="$HOME/.bashrc"
  [[ "${SHELL:-}" == *"zsh"* ]] && RC_FILE="$HOME/.zshrc"
  LINE="export OBSIDIAN_VAULT_PATH=\"$VAULT_PATH\""
  log "Set/update OBSIDIAN_VAULT_PATH in $RC_FILE"
  if [[ "$DRY_RUN" -eq 0 ]]; then
    tmp_rc="$(mktemp)"
    if [[ -f "$RC_FILE" ]]; then
      grep -v '^export OBSIDIAN_VAULT_PATH=' "$RC_FILE" > "$tmp_rc" || true
    fi
    printf '%s\n' "$LINE" >> "$tmp_rc"
    mv "$tmp_rc" "$RC_FILE"
  fi
fi

if [[ "$WITH_EXTERNAL" -eq 1 ]]; then
  for pkg in "${EXTERNAL_SKILLS[@]}"; do
    log "npx --yes skills add $pkg -g -y"
    if [[ "$DRY_RUN" -eq 0 ]]; then
      npx --yes skills add "$pkg" -g -y
    fi
    skill_name="${pkg##*@}"
    if [[ "$DRY_RUN" -eq 1 ]]; then
      log "Ensure AGY link for external skill $skill_name -> $AGY_SKILLS/$skill_name"
    elif [[ -d "$AGENTS_SKILLS/$skill_name" && ! -e "$AGY_SKILLS/$skill_name" ]]; then
      ln -s "$AGENTS_SKILLS/$skill_name" "$AGY_SKILLS/$skill_name"
    fi
  done
fi

echo ""
echo "Done. Restart your terminal/agent. See docs/setup.md for optional CLIs (uv, rtk, codegraph, mmdc, firecrawl-anydoc)."
echo "Note: windows-mcp is Windows-only and was skipped."

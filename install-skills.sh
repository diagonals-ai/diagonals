#!/bin/bash
set -euo pipefail
# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'
log_info()    { echo -e "${GREEN}[✓]${NC} $1"; }
log_section() { echo -e "\n${BLUE}━━━ $1 ━━━${NC}"; }
log_warn()    { echo -e "${YELLOW}[!]${NC} $1"; }
echo -e "${BLUE}"
echo "  ███████╗██╗  ██╗██╗██╗     ██╗     ███████╗"
echo "  ██╔════╝██║ ██╔╝██║██║     ██║     ██╔════╝"
echo "  ███████╗█████╔╝ ██║██║     ██║     ███████╗"
echo "  ╚════██║██╔═██╗ ██║██║     ██║     ╚════██║"
echo "  ███████║██║  ██╗██║███████╗███████╗███████║"
echo "  ╚══════╝╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚══════╝"
echo -e "${NC}"
echo "  Carlo Rimoldi — Skills Installer"
echo "  ~205 skill da 6 pacchetti"
echo ""
# Check npx
if ! command -v npx &> /dev/null; then
    echo "❌ npx non trovato. Installa Node.js prima di procedere."
    exit 1
fi
# ─────────────────────────────────────────────
log_section "1/6 — Anthropic Skills (17 skill)"
# ─────────────────────────────────────────────
npx skills add https://github.com/anthropics/skills -y
log_info "anthropics/skills installato"
# ─────────────────────────────────────────────
log_section "2/6 — Marketing Skills (32 skill)"
# ─────────────────────────────────────────────
npx skills add https://github.com/coreyhaines31/marketingskills -y
log_info "coreyhaines31/marketingskills installato"
# ─────────────────────────────────────────────
log_section "3/6 — Vercel Labs Agent Skills (4 skill)"
# ─────────────────────────────────────────────
npx skills add https://github.com/vercel-labs/agent-skills -y
log_info "vercel-labs/agent-skills installato"
# ─────────────────────────────────────────────
log_section "4/6 — Vercel Labs Skills (1 skill)"
# ─────────────────────────────────────────────
npx skills add https://github.com/vercel-labs/skills --skill find-skills -y
log_info "vercel-labs/skills (find-skills) installato"
# ─────────────────────────────────────────────
log_section "5/6 — Viccs Antigravity Skills (55 skill)"
# ─────────────────────────────────────────────
npx skills add https://github.com/pauloviccs/viccs_antigravity_skillscreator -y
log_info "pauloviccs/viccs_antigravity_skillscreator installato"
# ─────────────────────────────────────────────
log_section "6a/6 — Lovable Claude Code (2 skill)"
# ─────────────────────────────────────────────
npx skills add https://github.com/10k-digital/lovable-claude-code -y
log_info "10k-digital/lovable-claude-code installato"
# ─────────────────────────────────────────────
log_section "6b/6 — UI/UX Pro Max (1 skill)"
# ─────────────────────────────────────────────
npx skills add https://github.com/nextlevelbuilder/ui-ux-pro-max-skill --skill ui-ux-pro-max -y
log_info "nextlevelbuilder/ui-ux-pro-max-skill installato"
# ─────────────────────────────────────────────
log_section "6c/6 — Borghei Claude Skills (95 skill)"
# ─────────────────────────────────────────────
npx skills add https://github.com/borghei/claude-skills -y
log_info "borghei/claude-skills installato"
# ─────────────────────────────────────────────
echo ""
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}  ✅  ~205 skill installate con successo!${NC}"
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
log_warn "Ricorda: le skill sono disponibili per Claude Code e altri agenti AI compatibili."
log_warn "Per aggiornare in futuro: npx skills update"
echo ""

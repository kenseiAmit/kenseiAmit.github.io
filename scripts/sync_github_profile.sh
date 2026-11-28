#!/usr/bin/env bash
# Syncs:
#   1. Renames legacy *-energy-advisor-agent -> kenseiAmit/gridpulse-energy-advisor-agent & pushes 15-commit history + v1.0.0 tag
#   2. Pushes all 5 brand-sanitized repositories (NexusHub, CourtSidePro RAG, CarePulse GRC, Vanguard Bedrock & RAG Security)
#   3. Pushes kenseiAmit profile & kenseiAmit.github.io portfolio website (plus HF Space if HF_TOKEN is set)
set -euo pipefail

if [[ -z "${GITHUB_PAT:-}" ]]; then
  echo "Usage: GITHUB_PAT=\"<your_kenseiAmit_pat>\" [HF_TOKEN=\"<your_hf_token>\"] bash $0"
  exit 1
fi

SHOWCASE_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
NEW_REPO="gridpulse-energy-advisor-agent"

echo "1/4 Configuring kenseiAmit/${NEW_REPO} on GitHub & pushing main + v1.0.0 tag..."
NEW_CODE="$(curl -sS -o /dev/null -w "%{http_code}" \
  -H "Authorization: Bearer $GITHUB_PAT" \
  -H "Accept: application/vnd.github+json" \
  "https://api.github.com/repos/kenseiAmit/${NEW_REPO}")"

if [[ "$NEW_CODE" == "404" ]]; then
  LEGACY_REPO="$(curl -fsSL \
    -H "Authorization: Bearer $GITHUB_PAT" \
    -H "Accept: application/vnd.github+json" \
    "https://api.github.com/users/kenseiAmit/repos?per_page=100" | \
    python3 -c 'import json,sys; repos=json.load(sys.stdin); print(next((r["name"] for r in repos if r["name"].endswith("-energy-advisor-agent") and r["name"] != "gridpulse-energy-advisor-agent"), ""))')"

  if [[ -n "$LEGACY_REPO" ]]; then
    echo "  Renaming legacy repo kenseiAmit/${LEGACY_REPO} -> kenseiAmit/${NEW_REPO}..."
    curl -fsSL -X PATCH "https://api.github.com/repos/kenseiAmit/${LEGACY_REPO}" \
      -H "Authorization: Bearer $GITHUB_PAT" \
      -H "Accept: application/vnd.github+json" \
      -H "X-GitHub-Api-Version: 2022-11-28" \
      -d "{
        \"name\": \"${NEW_REPO}\",
        \"description\": \"GridPulse: Autonomous 7-Tool LangGraph Smart-Home Solar PV, EV, HVAC & Battery Time-of-Use Optimization Agent (100% Eval Pass · 95.8% Combined Score)\",
        \"homepage\": \"https://kenseiamit.github.io/portfolio/?system=${NEW_REPO}\"
      }" >/dev/null
    sleep 2
  else
    curl -fsSL -X POST "https://api.github.com/user/repos" \
      -H "Authorization: Bearer $GITHUB_PAT" \
      -H "Accept: application/vnd.github+json" \
      -H "X-GitHub-Api-Version: 2022-11-28" \
      -d "{
        \"name\": \"${NEW_REPO}\",
        \"description\": \"GridPulse: Autonomous 7-Tool LangGraph Smart-Home Solar PV, EV, HVAC & Battery Time-of-Use Optimization Agent (100% Eval Pass · 95.8% Combined Score)\",
        \"homepage\": \"https://kenseiamit.github.io/portfolio/?system=${NEW_REPO}\",
        \"private\": false,
        \"has_issues\": true,
        \"has_wiki\": false
      }" >/dev/null
  fi
fi

GIT_TERMINAL_PROMPT=0 git -C "$SHOWCASE_DIR/${NEW_REPO}" \
  -c "credential.helper=" \
  push "https://x-access-token:${GITHUB_PAT}@github.com/kenseiAmit/${NEW_REPO}.git" main:main --force --tags --quiet

echo "2/4 Pushing rebranded system repositories..."
REBRANDED_REPOS=(
  "nexushub-autonomous-knowledge-agent"
  "rag-gateway-eval-cost-controls"
  "clinical-ai-governance-fairness-audit"
  "bedrock-rag-threat-modeling-guardrails"
  "hardened-rag-agent-security-gateway"
)
for rname in "${REBRANDED_REPOS[@]}"; do
  echo "  -> kenseiAmit/${rname}"
  GIT_TERMINAL_PROMPT=0 git -C "$SHOWCASE_DIR/${rname}" \
    -c "credential.helper=" \
    push "https://x-access-token:${GITHUB_PAT}@github.com/kenseiAmit/${rname}.git" main:main --force --tags --quiet
done

echo "3/4 Pushing kenseiAmit/kenseiAmit profile README..."
GIT_TERMINAL_PROMPT=0 git -C "$SHOWCASE_DIR/kenseiAmit" \
  -c "credential.helper=" \
  push "https://x-access-token:${GITHUB_PAT}@github.com/kenseiAmit/kenseiAmit.git" main:main --force --quiet

echo "4/4 Pushing kenseiAmit/kenseiAmit.github.io portfolio website..."
GIT_TERMINAL_PROMPT=0 git -C "$SHOWCASE_DIR/kenseiAmit.github.io" \
  -c "credential.helper=" \
  push "https://x-access-token:${GITHUB_PAT}@github.com/kenseiAmit/kenseiAmit.github.io.git" main:main --force --quiet

if [[ -n "${HF_TOKEN:-}" ]]; then
  echo "Bonus: Syncing Hugging Face Space (kenseiamit/agentops-governance-sandbox)..."
  HF_USERNAME="kenseiamit" HF_TOKEN="$HF_TOKEN" bash "$SHOWCASE_DIR/hf-space-agentops-governance-demo/deploy_to_hf_spaces.sh"
fi

echo "Done! Published GridPulse + all 5 rebranded systems and synced @kenseiAmit + kenseiamit.github.io."

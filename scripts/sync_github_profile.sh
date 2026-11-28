#!/usr/bin/env bash
# Syncs:
#   1. kenseiAmit/omnitrainer-multimodal-service-trainer (creates repo if needed + pushes 16-commit history & v1.0.0 tag)
#   2. @kenseiAmit GitHub display name ("Amit Kumar") + 32-System bio
#   3. kenseiAmit/kenseiAmit profile README & kenseiAmit/kenseiAmit.github.io website
# Usage: GITHUB_PAT="<your_kenseiAmit_pat>" [HF_TOKEN="<your_hf_token>"] bash scripts/sync_github_profile.sh
set -euo pipefail

if [[ -z "${GITHUB_PAT:-}" ]]; then
  echo "Usage: GITHUB_PAT=\"<your_kenseiAmit_pat>\" [HF_TOKEN=\"<your_hf_token>\"] bash $0"
  exit 1
fi

SHOWCASE_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
NEW_REPO="omnitrainer-multimodal-service-trainer"

echo "1/4 Ensuring kenseiAmit/${NEW_REPO} exists on GitHub & pushing main + v1.0.0 tag..."
HTTP_CODE="$(curl -sS -o /dev/null -w "%{http_code}" \
  -H "Authorization: Bearer $GITHUB_PAT" \
  -H "Accept: application/vnd.github+json" \
  "https://api.github.com/repos/kenseiAmit/${NEW_REPO}")"

if [[ "$HTTP_CODE" == "404" ]]; then
  curl -fsSL -X POST "https://api.github.com/user/repos" \
    -H "Authorization: Bearer $GITHUB_PAT" \
    -H "Accept: application/vnd.github+json" \
    -H "X-GitHub-Api-Version: 2022-11-28" \
    -d "{
      \"name\": \"${NEW_REPO}\",
      \"description\": \"Zero-Trust Multimodal AI Customer Service Simulator & Pre-Inference Guardrail Platform (Pydantic AI · Google Gemini 2.5 · FastAPI · Gradio 5 · Arize Phoenix OpenTelemetry · 55/55 Pytest Gates)\",
      \"homepage\": \"https://kenseiamit.github.io/portfolio/?system=${NEW_REPO}\",
      \"private\": false,
      \"has_issues\": true,
      \"has_wiki\": false
    }" >/dev/null
fi

GIT_TERMINAL_PROMPT=0 git -C "$SHOWCASE_DIR/${NEW_REPO}" \
  -c "credential.helper=" \
  push "https://x-access-token:${GITHUB_PAT}@github.com/kenseiAmit/${NEW_REPO}.git" main:main --force --tags --quiet

curl -fsSL -X PUT "https://api.github.com/repos/kenseiAmit/${NEW_REPO}/topics" \
  -H "Authorization: Bearer $GITHUB_PAT" \
  -H "Accept: application/vnd.github+json" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  -d '{"names":["multimodal-ai","pydantic-ai","gemini","fastapi","opentelemetry","arize-phoenix","guardrails","llmops"]}' >/dev/null || true

echo "2/4 Updating @kenseiAmit GitHub Display Name, Bio & Core Repo Descriptions..."
curl -fsSL -X PATCH "https://api.github.com/user" \
  -H "Authorization: Bearer $GITHUB_PAT" \
  -H "Accept: application/vnd.github+json" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  -d '{
    "name": "Amit Kumar",
    "bio": "Data, MLOps & Agentic AI Engineer · IIT Kanpur · 32 Systems (MCP, A2A, ADK, LangGraph, AI Security & Cloud MLOps) → https://kenseiamit.github.io",
    "blog": "https://kenseiamit.github.io",
    "location": "Stockholm, Sweden"
  }' >/dev/null

curl -fsSL -X PATCH "https://api.github.com/repos/kenseiAmit/kenseiAmit" \
  -H "Authorization: Bearer $GITHUB_PAT" \
  -H "Accept: application/vnd.github+json" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  -d '{
    "description": "Executive engineering profile & 32-system architecture index for Amit Kumar (@kenseiAmit).",
    "homepage": "https://kenseiamit.github.io"
  }' >/dev/null

curl -fsSL -X PATCH "https://api.github.com/repos/kenseiAmit/kenseiAmit.github.io" \
  -H "Authorization: Bearer $GITHUB_PAT" \
  -H "Accept: application/vnd.github+json" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  -d '{
    "description": "Interactive engineering portfolio & runtime trace replay showcase across 32 Agentic AI, AI Security & Cloud MLOps systems.",
    "homepage": "https://kenseiamit.github.io"
  }' >/dev/null

echo "3/4 Pushing kenseiAmit/kenseiAmit, kenseiAmit.github.io & sanitized system repositories..."
GIT_TERMINAL_PROMPT=0 git -C "$SHOWCASE_DIR/kenseiAmit" \
  -c "credential.helper=" \
  push "https://x-access-token:${GITHUB_PAT}@github.com/kenseiAmit/kenseiAmit.git" main:main --force --quiet

GIT_TERMINAL_PROMPT=0 git -C "$SHOWCASE_DIR/kenseiAmit.github.io" \
  -c "credential.helper=" \
  push "https://x-access-token:${GITHUB_PAT}@github.com/kenseiAmit/kenseiAmit.github.io.git" main:main --force --quiet

echo "4/4 Syncing all sanitized public repositories to GitHub..."
for repo_path in "$SHOWCASE_DIR"/*; do
  [[ -d "$repo_path/.git" ]] || continue
  repo_name="$(basename "$repo_path")"
  if [[ "$repo_name" == "kenseiAmit" || "$repo_name" == "kenseiAmit.github.io" || "$repo_name" == "hf-space-agentops-governance-demo" || "$repo_name" == "$NEW_REPO" ]]; then
    continue
  fi
  echo "  -> kenseiAmit/${repo_name}"
  GIT_TERMINAL_PROMPT=0 git -C "$repo_path" \
    -c "credential.helper=" \
    push "https://x-access-token:${GITHUB_PAT}@github.com/kenseiAmit/${repo_name}.git" main:main --force --tags --quiet
done

if [[ "${SYNC_ALL_REPOS:-0}" == "1" ]]; then
  echo "Bonus: Syncing all local project repositories..."
  for repo_path in "$SHOWCASE_DIR"/*; do
    [[ -d "$repo_path/.git" ]] || continue
    repo_name="$(basename "$repo_path")"
    if [[ "$repo_name" == "kenseiAmit" || "$repo_name" == "kenseiAmit.github.io" || "$repo_name" == "hf-space-agentops-governance-demo" || "$repo_name" == "$NEW_REPO" ]]; then
      continue
    fi
    GIT_TERMINAL_PROMPT=0 git -C "$repo_path" \
      -c "credential.helper=" \
      push "https://x-access-token:${GITHUB_PAT}@github.com/kenseiAmit/${repo_name}.git" main:main --force --quiet
  done
fi

if [[ -n "${HF_TOKEN:-}" ]]; then
  echo "Bonus: Syncing Hugging Face Space (kenseiamit/agentops-governance-sandbox)..."
  HF_USERNAME="kenseiamit" HF_TOKEN="$HF_TOKEN" bash "$SHOWCASE_DIR/hf-space-agentops-governance-demo/deploy_to_hf_spaces.sh"
fi

echo "Done! Published kenseiAmit/${NEW_REPO} (with atomic commits & v1.0.0 tag) and updated @kenseiAmit + kenseiamit.github.io (32 Systems)."

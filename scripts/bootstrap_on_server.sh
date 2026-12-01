#!/usr/bin/env bash
# Run ON ubuntu@51.158.36.151 (needs `gh` logged in as an admin of the hermescenter org).
# Creates hermescenter/opensource1st (public), pushes this folder, enables Pages with custom domain.
set -euo pipefail
ORG=hermescenter; REPO=opensource1st; DOMAIN=opensource1st.hermescenter.org
SRC=$(mktemp -d)
git clone -q --depth 1 -b claude/vibrant-heisenberg-kn3bep git@github.com:fpietrosanti/selective-copy-trader.git "$SRC/s"
mkdir -p ~/$REPO && cp -a "$SRC/s/opensource1st/." ~/$REPO/ && cd ~/$REPO
gh repo view $ORG/$REPO >/dev/null 2>&1 || gh repo create $ORG/$REPO --public \
  --description "Open Source First: ongoing agentic comparative research on pre-market software evaluation in EU public procurement" \
  --homepage https://$DOMAIN
[ -d .git ] || { git init -q -b main; git remote add origin git@github.com:$ORG/$REPO.git; }
git add -A && git commit -qm "Open Source First v0.1.0" || true
git push -u origin main
gh api -X POST repos/$ORG/$REPO/pages -f build_type=workflow 2>/dev/null || gh api -X PUT repos/$ORG/$REPO/pages -f build_type=workflow
gh api -X PUT repos/$ORG/$REPO/pages -f cname=$DOMAIN
gh workflow run pages.yml -R $ORG/$REPO || true
echo "Now add DNS: CNAME $DOMAIN -> $ORG.github.io ; then enable 'Enforce HTTPS' in repo Settings > Pages."

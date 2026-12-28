#!/bin/bash
# Progress of the 27/12 session from the files on disk (read-only).
cd "$(dirname "$0")"
echo "legal: research $(ls legal/*-research.md 2>/dev/null | wc -l)/28, verify $(ls legal/*-verify.md 2>/dev/null | wc -l)/28, policy $(ls legal/*-policy.md 2>/dev/null | wc -l)/28"
echo "subnational: units $(ls subnational/*/*.json 2>/dev/null | wc -l)/67, verified $(grep -l '"verified"' subnational/*/*.json 2>/dev/null | wc -l), merged $(ls subnational/*.merged.json 2>/dev/null | wc -l)/5"
echo "audit: bodies $(ls -d audit/*/ 2>/dev/null | wc -l)/106, with findings $(ls audit/*/findings.md 2>/dev/null | wc -l), verified $(grep -l '^#.*Verification' audit/*/findings.md 2>/dev/null | wc -l), candidates $(cat audit/*/new_case_candidates.jsonl 2>/dev/null | wc -l)"
echo "jurisdictions: drafts $(ls jurisdictions/*.json 2>/dev/null | wc -l)/15, verified $(grep -l 'Verification' jurisdictions/*.md 2>/dev/null | wc -l)"

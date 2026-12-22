#!/usr/bin/env python3
"""pqyet — Are we PQ yet?

Tracks the PRs that carry Solana's post-quantum migration, straight from the
GitHub API:

  SIMD-0781 / SIMD-0782 (solana-improvement-documents#781, #782)
  agave #22 / #23        (apfitzge/agave)
  pq-key-registry #71 / #79 (solana-program/pq-key-registry)

Target: February 2027 (PQC signatures live on mainnet — @solana, Dec 20 2026).

Usage:
    python3 pqyet.py             # human table
    python3 pqyet.py --json      # full status (same shape as the site API)
    python3 pqyet.py --badge     # shields.io endpoint JSON

Set GITHUB_TOKEN to raise the API rate limit (optional).
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

TARGET = datetime(2027, 2, 1, tzinfo=timezone.utc)
TRACK = [
    ("solana-foundation/solana-improvement-documents", 781, "SIMD-0781 · witness separation + byte-weighted fees"),
    ("solana-foundation/solana-improvement-documents", 782, "SIMD-0782 · Q-day cutover + two-stage recovery"),
    ("apfitzge/agave", 22, "agave #22 · witness-byte cost accounting (0781 impl)"),
    ("apfitzge/agave", 23, "agave #23 · two-stage recovery prototype"),
    ("solana-program/pq-key-registry", 71, "pq-key-registry #71 · v2 timelocks + wire tiers"),
    ("solana-program/pq-key-registry", 79, "pq-key-registry #79 · compact Merkle proofs"),
]


def gh(path):
    hdrs = {"User-Agent": "opengrant-pqyet", "Accept": "application/vnd.github+json"}
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        hdrs["Authorization"] = "Bearer " + tok
    req = urllib.request.Request("https://api.github.com" + path, headers=hdrs)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())


def status():
    items = []
    for repo, num, label in TRACK:
        try:
            d = gh(f"/repos/{repo}/pulls/{num}")
            items.append({
                "label": label, "repo": repo, "num": num,
                "title": d.get("title") or "",
                "state": d.get("state") or "?",
                "merged": bool(d.get("merged")),
                "updated": d.get("updated_at"),
                "url": d.get("html_url") or f"https://github.com/{repo}/pull/{num}",
            })
        except Exception as e:
            items.append({"label": label, "repo": repo, "num": num, "error": str(e)[:120],
                          "url": f"https://github.com/{repo}/pull/{num}"})
    merged = sum(1 for x in items if x.get("merged"))
    opened = sum(1 for x in items if x.get("state") == "open" and not x.get("merged"))
    verdict = "YES" if (items and merged == len(items)) else "NOT YET"
    left = int((TARGET - datetime.now(timezone.utc)).total_seconds() // 86400)
    return {
        "generated": int(datetime.now(timezone.utc).timestamp()),
        "target": TARGET.date().isoformat(),
        "days_left": left,
        "verdict": verdict, "merged": merged, "open": opened, "total": len(items),
        "prs": items,
    }


def badge(d):
    return {"schemaVersion": 1, "label": "PQ yet?",
            "message": f"{d['verdict']} · {d['merged']}/{d['total']} merged",
            "color": "red" if d["verdict"] != "YES" else "brightgreen"}


def table(d):
    out = [f"{d['verdict']} · {d['merged']}/{d['total']} merged · {d['open']} open · {d['days_left']} days to {d['target']}", ""]
    for p in d["prs"]:
        st = "error" if p.get("error") else ("merged" if p["merged"] else p["state"])
        out.append(f"  {st:<7} {p['repo']}#{p['num']:<4} {(p.get('updated') or '')[:10]}  {p['label']}")
    return "\n".join(out)


if __name__ == "__main__":
    d = status()
    if "--badge" in sys.argv:
        print(json.dumps(badge(d)))
    elif "--json" in sys.argv:
        print(json.dumps(d, indent=2))
    else:
        print(table(d))

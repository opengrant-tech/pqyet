# pqyet

**Are we PQ yet?** — the live tracker for Solana's post-quantum migration.

[![badge](https://img.shields.io/endpoint?url=https%3A%2F%2Fwww.opengrant.tech%2Fpqyet%2Fapi%2Fbadge)](https://www.opengrant.tech/pqyet)
[![license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![target](https://img.shields.io/badge/target-Feb%202027-9945FF)](https://x.com/solana/status/2134683681398612105)

Solana core developers are targeting **February 2027** for post-quantum signatures and consensus
safety ([@solana, Dec 20 2026](https://x.com/solana/status/2134683681398612105)). This repo tracks
the PRs that carry the migration, straight from the GitHub API, and answers one question: **are we
PQ yet?**

Live page: <https://www.opengrant.tech/pqyet>

---

## Now (snapshot 2026-12-22, `results/snapshot.json`)

```
NOT YET · 0/6 merged · 3 open · 40 days to 2027-02-01
```

| state | PR | updated | what |
|---|---|---|---|
| closed | [SIMD-0781](https://github.com/solana-foundation/solana-improvement-documents/pull/781) | 2026-12-22 | witness separation + byte-weighted fees |
| closed | [SIMD-0782](https://github.com/solana-foundation/solana-improvement-documents/pull/782) | 2026-12-22 | Q-day cutover + two-stage recovery |
| open | [agave #22](https://github.com/apfitzge/agave/pull/22) | 2026-12-22 | witness-byte cost accounting (0781 impl) |
| open | [agave #23](https://github.com/apfitzge/agave/pull/23) | 2026-12-22 | two-stage recovery prototype |
| closed | [pq-key-registry #71](https://github.com/solana-program/pq-key-registry/pull/71) | 2026-12-20 | v2 timelocks + wire tiers |
| open | [pq-key-registry #79](https://github.com/solana-program/pq-key-registry/pull/79) | 2026-12-22 | compact Merkle proofs |

"closed" = closed without merge. None of the six is merged yet — the migration lives in
prototype branches.

## Timeline (@solana, Dec 20 2026)

| when | milestone |
|---|---|
| Jul 2026 | Quantumglow proposal published |
| Oct 2026 | PQC Agave prototype cluster |
| Dec 2026 | PQC Agave public testnet |
| Dec 2026 | PQC multisig on mainnet |
| **Feb 2027** | **PQC signatures live on mainnet** |
| **Feb 2027** | **PQC finality and consensus safety on mainnet** |

## How it works

`pqyet.py` asks the GitHub API for each tracked PR (`GET /repos/:owner/:repo/pulls/:n`), derives
`state` / `merged` / `updated`, counts merged & open, and computes days to the 2027-02-01 target.

```sh
python3 pqyet.py            # human table
python3 pqyet.py --json     # full status (same shape as the site API)
python3 pqyet.py --badge    # shields.io endpoint JSON
```

Stdlib only (`urllib` + `json`). No token needed; set `GITHUB_TOKEN` to raise the 60 req/hr limit.

### Endpoints (on opengrant.tech)

| route | what |
|---|---|
| `/pqyet` | the page |
| `/pqyet/api/status` | JSON status (cached 15 min) |
| `/pqyet/api/badge` | shields.io endpoint JSON (`PQ yet? · NOT YET · 0/6 merged`) |

The README badge at the top is this endpoint, live via `img.shields.io/endpoint`.

## Files

```
pqyet.py               fetch + compute (GitHub API, stdlib only)
pqyet.html             the page served at opengrant.tech/pqyet
results/snapshot.json  the numbers above, frozen
```

## Related

- [pq-verify-sbf](https://github.com/opengrant-tech/pq-verify-sbf) — ML-DSA-44 in SBF exceeds the 1.4M CU cap
- [pq-bandwidth](https://github.com/opengrant-tech/pq-bandwidth) — what 2,420 B signatures cost Solana's network
- [pqphone-bench](https://github.com/opengrant-tech/pqphone-bench) — ML-DSA-44 on a $150 phone

## License

MIT — see [LICENSE](LICENSE). Independent; not affiliated with the Solana Foundation or Anza.

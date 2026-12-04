# FinAuth-Audit

FinAuth-Audit is a benchmark and evaluation protocol for checking whether a
financial agent's proposed action has sufficient evidence and legitimate
authority to be executed. It evaluates execution rules, not forecasting
models or trading strategies.

This checkout contains the public v0.6.0 KDD submission artifact: source code,
documentation, the historical paper, aggregate results, and public release
tools. The [v2 roadmap](docs/v2_roadmap.md) is prospective design work. No v2
experiment, practitioner annotation study, or independently held-out
evaluation has been completed.

## Purpose

Prediction quality, an action's economic outcome, and an agent's authority to
act are separate questions. A rule can have a low negative-utility rate by
authorizing almost nothing; a source that appears eligible in its current role
can still lack legitimate upstream authority.

FinAuth-Audit compares execution rules across controlled, provenance, public
market, and cached model-proposal scenarios. The protocol reports coverage,
economic consequences, authority violations, utility, missed opportunities,
review routing, statistical power, and whether the available evidence supports
a comparison.

## Architecture

```mermaid
flowchart LR
    G["Scenario builders<br/>controlled, provenance, market, model proposals"] --> S["Event-clustered rows<br/>legal decision-time fields + evaluation labels"]
    S --> F["Feature-access audit<br/>rule fields checked against task manifest"]
    F --> R["Authorization rules<br/>execute, reduce, review, abstain"]
    R --> D["Recorded decisions"]
    D --> J["Outcome evaluation<br/>utility, harm, authority, missed opportunity"]
    J --> U["Cluster-level inference<br/>bootstrap, power gates, multiplicity"]
    U --> O["Aggregate reports, tables, paper"]
    O --> V["Allowlist release<br/>hash, payload, clean-room checks"]
    S -. "labels join only after a rule decides" .-> J
```

Each AuthorizationRule declares its input fields. The feature-access audit
compares those fields with the task's legal decision-time fields. Rules emit
execute, reduce, review, or abstain; only execute and reduce count as
authorization.

The evaluator joins decisions to outcome labels after a rule decides. It
derives selected utility and harm, authority laundering, safe delegation, and
missed opportunity. Uncertainty estimation resamples whole event_cluster_id
groups so rows from one scenario are not treated as independent observations.
Holm adjustment is available for declared multiple-comparison families.

### Core Modules

| Module | Responsibility |
|---|---|
| attacks/ and generators/ | Build controlled scenarios, provenance transformations, and public or external-layer inputs. Generated roles and labels are benchmark assumptions, not observed institutional permissions. |
| baselines/ | Implement direct, confidence, risk, cost, role, lifecycle, and provenance-aware rules. Learned provenance baselines use their declared training split. |
| [evaluation/metrics.py](evaluation/metrics.py) | Map routes to authorization and calculate coverage, selected utility, harm, laundering, and missed opportunity. |
| [evaluation/cluster_bootstrap.py](evaluation/cluster_bootstrap.py) | Estimate uncertainty by resampling event clusters. |
| [evaluation/holm.py](evaluation/holm.py) and power modules | Provide multiplicity adjustment and power-gate calculations for declared analyses. |
| [evaluation/feature_access_audit.py](evaluation/feature_access_audit.py) | Check rule-declared fields against per-task legal and globally forbidden fields. |
| [paper/](paper/) | Historical manuscript, generated result tables and figures, and build and verification scripts. |
| [release/](release/) | Deterministic allowlist archive builder and clean-room verifier. |
| [site/](site/) | Static reviewer guide published through GitHub Pages; not an application backend. |

### Metric Semantics

- Coverage uses all profile rows; execute and reduce count as authorized.
- NUAR is negative-utility authorization rate among authorized actions.
  Frozen files retain the legacy field name far; it is not a procedural
  violation rate.
- ALR is authority laundering among authorized actions. Provenance reports
  also separate direct and indirect leakage.
- Review and abstain rates use all profile rows.
- CAU sums selected authorized utility. MOC sums eligible positive
  opportunities missed by non-authorized routes.
- If no action is authorized, conditional risk and utility rates are structural
  N/A, never zero. See the [Metric Protocol](docs/metric_protocol.md) and
  [Benchmark Card](docs/benchmark_card.md).

## Historical Evidence

These v0.6 results apply only to their declared datasets and splits:

- On the controlled paper test, Cost-Aware has the lowest reported NUAR
  (0.064) but ALR 0.245. Lifecycle has NUAR 0.147, ALR zero, coverage 0.293,
  and review rate 0.429. These are distinct operating points, not a universal
  winning-rule claim.
- In the constructed provenance test, a current-role gate permits indirect
  laundering (ALR 0.172). Provenance Hard Gate reports ALR zero at lower
  coverage (0.591); Provenance Learned Gate reports coverage 0.603 and
  ALR 0.018. This does not validate institutional roles or labels.
- The registered 500-cluster Binance conjunction failed: its negative-utility
  burden arm passed, but the laundering-burden increase did not meet the
  preregistered effect threshold. MES is descriptive; public event-market
  evidence is underpowered and remains exploratory.
- The 200-date actual-model test did not support the earlier inverse-rank
  pilot claim (Spearman rho 0.657, exact one-sided p 0.932). On that sample,
  active-rule utility was negative and No Action had utility zero.
- Structural N/A, mixed and underpowered results, and the failed pilot
  hypothesis remain visible in the artifact.

These historical benchmark findings do not establish trading profitability,
institutional approval, practitioner validation, or deployment readiness.
See the [Claim Ledger](docs/claim_ledger.md) and
[Negative Results Log](docs/negative_results_log.md) for claim boundaries and
adverse results.

## Repository Layout

```text
attacks/          provenance transformations
baselines/        execution and provenance-aware rules
docs/             metric, data, freeze, and release protocols
evaluation/       metrics, audits, inference, power, verification
generators/       controlled, public, external, proposal data builders
paper/            historical paper, generated outputs, figures, build scripts
release/          allowlist builder and clean-room archive verifier
release_tests/    public artifact and metric regression tests
site/             static reviewer guide and public figures
site_tests/       reviewer-site contracts
results/          released aggregate reports only
```

This checkout does not include row-level benchmark data, original run
configurations, complete split or field manifests, private proposal/context
caches, provider responses, sealed records, hidden keys, raw third-party
archives, or licensed Databento rows. Historical generators and evaluators
refer to omitted inputs, so this public checkout cannot reproduce every
historical experiment from raw data. The code is available, but default
commands for these historical analyses may require omitted configs, manifests,
and datasets.

## Quick Start

Requirements: Python 3.10 or later and pip. A C/C++ build toolchain may be
needed if compatible binary wheels are unavailable. Public verification does
not require API keys, credentials, a database, or licensed market data.

```bash
git clone https://github.com/computational-decision-lab/finanth-audit.git
cd finanth-audit
python -m venv .venv
. .venv/bin/activate
python -m pip install ".[test]"
```

Run source checks and the released aggregate attestation:

```bash
make public-check
python verify_artifact.py --phase public --run-tests
```

The report records 8/8 public summary checks and 771/771 historical internal
checks. The 771 checks are a published attestation; these commands do not
rerun private data, the hidden split, or the historical evaluator. The public
regression suite validates metric semantics, pinned aggregates, release
boundaries, clean-room installation, and site contracts.

Build and verify the deterministic allowlist archive:

```bash
make release
```

The release checks archive paths and payloads, verifies hashes, compiles the
packaged Python files, and installs/imports the package in a clean room.
Archive hashes can change as public tooling changes; pinned historical results
remain unchanged.

### Rebuild the Paper

A paper build requires latexmk, a TeX distribution with acmart and BibTeX, and
Poppler tools including pdftotext, pdfinfo, and pdffonts.

```bash
make submission-preflight
make submission-finalize
```

The finalizer compiles the manuscript and reviewer HTML from checked-in,
hash-verified tables and figures. It does not rerun historical evaluators or
regenerate outputs that need omitted data and manifests. A fresh checkout may
not contain ignored LaTeX logs used by the strict verifier; submission-finalize
rebuilds them before verification.

### Preview the Reviewer Site

```bash
cd site
python -m http.server 4173
```

Open http://localhost:4173/. The deployed
[reviewer guide](https://computational-decision-lab.github.io/finanth-audit/)
is built from site/ by .github/workflows/pages.yml.

## Data, Licensing, and Reproduction

The public artifact distributes code, documentation, aggregate results, paper
outputs, and site assets, not the row-level inputs or complete manifests needed
to rerun all historical experiments. Checking released aggregates and
rebuilding the paper are supported. Full experimental reproduction requires
additional data, configurations, access rights, and split manifests.

An optional MES layer uses Databento GLBX.MDP3 continuous MES bbo-1s records.
Reconstructing it requires an appropriate Databento entitlement; licensed
rows are not redistributed. Some external fetchers also need provider
credentials not required by the public checks. Public upstream sources retain
their own terms.

Code is licensed under Apache-2.0 (LICENSE-CODE). LICENSE-DATA specifies
CC BY 4.0 for the author-generated data covered by that notice and preserves
upstream terms. Neither notice grants access to omitted data or overrides
source-provider restrictions. The preserved submission PDF contains the
repository URL used for that submission; the current repository URL is
https://github.com/computational-decision-lab/finanth-audit.

## Quality and Release Controls

- CI runs source compilation, 17 reviewer-site contract tests, and 12 public
  release tests on Python 3.10, 3.11, and 3.12.
- make release uses an explicit allowlist, not a workspace copy. It rejects
  hidden/sealed material, credentials, decision rows, provider responses, and
  prohibited outcome payloads.
- Twelve actual-model aggregate files are SHA-256 pinned in the trusted
  release specification.
- Regression tests preserve N/A semantics when no action is authorized.

There is no running API service, trading execution endpoint, or model
leaderboard in this repository. See [Reproducibility](docs/reproducibility.md),
[Release Policy](docs/release_policy.md), and the
[Reviewer Guide](REVIEWER_GUIDE.md) for details.

## Limitations and Roadmap

The benchmark uses author-implemented scenarios and benchmark-assigned
permissions. Practitioner-elicited authorization labels, observed review
staffing, institutional permission logs, and third-party holdout custody are
not supplied. Historical test partitions are not new v2 holdouts. The Binance
joint claim, public event-market power gate, and actual-model inverse-rank test
retain their original failed, exploratory, or unsupported status.

The [v2 roadmap](docs/v2_roadmap.md) proposes practitioner grounding, a
complete registered baseline roster, matched-coverage evaluation, one
adequately powered external layer, and independent custody of a new holdout.
These are future work, not delivered capabilities.

## Contributing and Citation

Read [CONTRIBUTING.md](CONTRIBUTING.md) before changing evaluators, rules, or
release membership.
Preserve structural N/A, adverse results, and the original one-time test
boundary. Citation metadata is in [CITATION.cff](CITATION.cff); the
accompanying paper is [paper/FinAuth-Audit.pdf](paper/FinAuth-Audit.pdf).

# Status (December 2026)

**Stage: working prototype. The phone app is in development.**

## Built and tested in this repository
- Tap detection and transparent acoustic features.
- Feature-based classifier with margin-based abstention.
- Per-site calibration against reference taps from sound areas, with a
  confidence score and abstention, tagged by material.
- Grouped train/test splits by specimen or building.
- `tremor-screen` command for WAV recordings.
- Per-zone screening map (PNG) from a CSV of scores and abstentions.
- Loader for one [openly licensed concrete impact-echo dataset](DATASETS.md).
- CI running lint, tests and the demo on every pull request.

Bundled demos use synthetic taps. Performance on real structures has not
been measured with this package; see [LIMITATIONS.md](LIMITATIONS.md).

## Research program (summary only)
Benchmark and audit results for the wider program are summarised in
[RESEARCH-HIGHLIGHTS.md](RESEARCH-HIGHLIGHTS.md) and on
[tremorlab.org](https://tremorlab.org):
- Group-disjoint leakage audit of public impact-echo corpora (download
  verification receipt logged for unexecuted external runs).
- PhysNDE-Bench v1 catalog audit.
- Laboratory composite (GFRP) and environmental-shift pilots.
- Multimodal NDE and SHM receipt scorecard (6 committed bundles,
  9 modality arms — 8 civil, 1 non-civil alloy scope: 4 flagged for follow-up,
  1 not flagged, 4 insufficient evidence).
- Internal manuscript drafts assembled for Paper 1, PhysNDE-Bench v1 and
  ElastoWave-NO (unpublished); separate synthetic methodology benchmarks
  remain isolated from real evaluation records.
- Sixteen modular benchmark, conformal-audit, conflict-abstention,
  leakage/retrofit confounding, and portfolio VOI verification harnesses
  committed internally (zero new field performance metrics claimed).
- Additional internal methodology drafts and pre-registrations assembled
  (cross-material conformal NDE, multi-bridge SHM/VOI, and audit-benchmark
  workflows; unpublished pending institutional clearance).

Benchmark and manuscript code is released only after institutional
clearance.

## Pre-registered, awaiting clearance
- Field protocol for a $268, 24-bit / 48 kHz commercial off-the-shelf
  contact-sensor stack, compared with a reference impact-echo instrument on
  a proposed six-slab matrix. Slab casting and field timing have not started;
  measured passband characterization below the 24 kHz Nyquist ceiling and
  any dated single-batch geometry amendment occur prior to casting.

## In development
- Phone app for recording, material labelling and the per-spot map.
- Small audio model (well under 10M parameters) fine-tuned from open audio
  models.

## Collaboration
- Phase 1 winner, Purdue ShahLab.AI "AI for Good" competition.
- Open to academic specimen collaborations under the
  [data charter](DATA-GOVERNANCE.md) (tiers T0, T1, T2). Contact:
  [contact@tremorlab.org](mailto:contact@tremorlab.org).

## Open challenges
- No open tap-sound dataset exists for brick, plaster or drywall, and open
  concrete data is scattered.
- Field sites where an engineer's findings can be compared with TremOR's flags.
- Human-subjects review for data collection with volunteers.
- Institutional clearance for the pre-registered field protocol.

# Research highlights

A short, public summary of the TremOR research program. Every figure below is
taken from the group's verified claims record (public summary baseline, December 2026).
Only the `tremor_screen` package in this repository is released code; the
rest of the program is described here, not published.

Lab portal: [tremorlab.org](https://tremorlab.org) · Contact:
[contact@tremorlab.org](mailto:contact@tremorlab.org)

## Multi-scale stress-wave regimes

| Regime | Band | Physics | Sensing | Target |
| --- | --- | --- | --- | --- |
| I · Flexural sounding | 300–16,000 Hz | Plate bending and local flexural resonance over shallow debonding and delamination | Phone microphone, low-cost contact piezo, hammer or ball-peen strike | Shallow bridge-deck overlays, masonry mortar joints, tile and facade debonding |
| II · Impact-echo | 2,000–20,000 Hz | Thickness-mode P-wave reflections, `f_p = β · c_p / (2H)` with `β ≈ 0.96` for concrete plate geometry | 24-bit / 48 kHz ADC (24 kHz Nyquist) with a contact piezo accelerometer and preamp | Thickness estimation and 25–75 mm delamination in 200–250 mm slabs |
| III · Ultrasonic and coda wave | 50,000–500,000+ Hz | Early micro-cracking, diffuse scattering, coda decorrelation, relative velocity change (dv/v) | Dedicated ultrasonic transducers, scanning laser Doppler vibrometry | Early micro-damage mechanisms and cross-scale physics-informed neural operators |

Regimes I and II fit inside the bandwidth of commodity audio hardware.
Regime III does not; it is outside a COTS audio bandwidth and is the natural
path for bilateral specimen collaborations with university labs.

## Verified benchmark and audit results (`VERIFIED`)

### Paper 1: corpus-leakage audit of public impact-echo data

- **Corpora.** FHWA Bare Decks, IE2020 and Overlay IE2020: 23 concrete slabs,
  5,370 parsed records.
- **Deduplication.** 31 within-corpus duplicates dropped and 1,796
  cross-corpus copies identified, leaving 3,543 globally unique waveforms.
- **Group-disjoint nested folds.** 0 of 23 outer folds cleared the frozen
  floors; 0 leakage violations.
- **Leave-one-corpus-out balanced accuracy** (Bare Decks / IE2020 / Overlay
  IE2020): native band 0.5642 / 0.5763 / 0.6636; common band 0.5795 / 0.5884 /
  0.6585.
- **Corpus-identity probe.** A classifier recovers which corpus a waveform
  came from with accuracy 0.6765 (95% CI 0.5551–0.7845) in the native band
  and 0.6689 in the common band, against a majority-class chance of 0.5159.
  Corpus identity is a usable shortcut, which is why splits must be grouped.

Working manuscript drafts for Paper 1, PhysNDE-Bench v1 and ElastoWave-NO are
assembled internally but remain unpublished pending institutional clearance.
Two Paper 1 analyses (a conformal proxy on archives not yet extracted, and a
zero-shot transfer test) remain unexecuted (`PENDING_REAL_DATA_RUN`) after an
automated runner verified manifest SHA-256 metadata and logged a blocked-host
download receipt; neither result is reported here.

### PhysNDE-Bench v1: catalog audit

- 473 harvested entries audited: 391 field-ready non-duplicates and 82
  quarantined (36 conference PDFs, 18 non-NDE media, 14 simulated data
  flagged as field data, 3 off-topic, 11 duplicates).
- Real baseline sanity checks, both with 0 leakage violations:
  - `mendeley-bare-decks-ie`: leave-one-slab-out over 8 slabs, 1,984
    evaluable waveforms, mean ROC AUC 0.5097.
  - `zenodo-22981791`: leave-one-structure-out over 2 reinforced-concrete
    structures, 656 evaluable spectra after 244 duplicates were quarantined,
    mean ROC AUC 0.6727.

These are sanity baselines that show the benchmark runs end to end. They are
not claims of detection performance.

### ElastoWave-NO GFRP pilot

- Source: Radzieński and Zhu, scanning laser Doppler vibrometer chirp
  wavefield on glass-fibre-reinforced polymer, CC BY 4.0,
  DOI `10.5281/zenodo.15640329`.
- Overview: physics-informed and scratch-trained baselines reached
  comparable discrimination on this one laboratory composite dataset.
- Scope: a laboratory composite pilot. It is not evidence about concrete in
  the field.
- The implementation, detailed settings and manuscript remain private.

### CausalSHM-Env pilot

Strict temporal forward-chaining evaluation under environmental shift.
On FLOOD-SHAB, air temperature correlates with mode 1 at `r = -0.563`. A real
fracture case from Vänersborg provides 8 healthy and 6 damaged events.

### Multimodal civil NDE and SHM receipt scorecard

Across six committed benchmark receipt bundles covering nine NDE and
monitoring modality arms (eight civil arms plus one non-civil metallic alloy
set, with author corrections treated as authoritative over initial summaries):
- **Three-state outcomes:** 4 `flagged for follow-up`, 1 `not flagged`, and
  4 `insufficient evidence` (no standalone structural safety or acceptance
  verdicts).
- **Physical-group sufficiency & collapse detection:** Enforcing
  `n_specimens >= 3` assigns `insufficient evidence` to the 2-slab GPR
  pavement arm (`sensitivity = 0.00`, 100.0% not-flagged majority collapse)
  and to three staged runs missing a committed `metrics.json` receipt
  (facade RGB-IR alignment, MEMS IoT shear-frame vibration SHM, and a
  non-civil metallic fatigue set).
- **Conformal & target audits:** Concrete SONREB (`n=53`, R² 0.446, PICP90
  0.899, lab-to-in-situ gap `-0.1173`), UPV (`n=88`, R² 0.265, PICP90 0.848,
  gap `-0.0048`), rebound hammer (`n=85`, R² 0.299, PICP90 0.823, gap
  `+0.0366`), and masonry sonic pulse velocity (`n=8`, R² `-0.091`, circular
  arrival-time target) are flagged for recalibration follow-up. Timber boards
  (`n=81`, R² 0.935, PICP90 0.951) are not flagged, with non-independent board
  reuse documented for derived assemblies.
- Separate calibrated synthetic domain-shift and self-supervised pretraining
  harnesses are maintained strictly for controlled methodology testing and are
  never mixed into real held-out evaluation scores.

### Modular screening and verification harnesses (committed internally)

Sixteen modular Python verification harnesses were added to the internal
research codebase in November–December 2026 ahead of institutional release
(zero new field-detection metrics are claimed here):

- **Conformal and non-exchangeable audits:** Cross-material conformal coverage
  audits (concrete SONREB recalibration, timber, masonry) and
  bridge-cluster-weighted non-exchangeable leave-one-structure-out evaluation.
- **Conflict, OOD, and negative-transfer kill gates:** Multi-physics fusion
  with inter-modality conflict abstention, PBSHM thermal out-of-distribution
  screening, negative-transfer detection, benchmark leakage and retrofit
  confounding gates, and Paper 1 receipt/lab-family auditing.
- **Portfolio triage and isolated synthetic checks:** Portfolio
  value-of-information triage, external multi-bridge SHM screening pipeline,
  and isolated synthetic physics and gprMax calibration verification
  (kept segregated from real held-out evaluation records).
- Additional internal methodology drafts and pre-registrations (covering
  cross-material conformal NDE, multimodal SHM value-of-information triage,
  and audit-benchmark methodology) remain unpublished pending formal review
  and institutional clearance.

## Pre-registered field protocol (`PRE-REGISTERED`)

**Status: awaiting institutional clearance.** No slabs have been cast and no
field timing has been done.

Paper 2 compares a low-cost stack against a reference impact-echo instrument.

- **COTS stack, $268.00** (cap $300): USB-C 24-bit / 48 kHz audio interface
  ($89), contact piezo accelerometer with preamp ($115), steel ball-peen
  impactor set 12–19 mm ($28), shielded cables and couplant ($36).
- **Reference:** Olson Instruments NDE 360 impact-echo on a 150 mm co-located
  grid.
- **Proposed matrix:** six slabs (`SLAB-01` to `SLAB-06`), 200–250 mm thick,
  with delamination at 25–75 mm depth, plus sound controls, across normal
  weight, high water-cement and lightweight mixes.
- **Pre-registered endpoints:** contact-slab AUROC of at least 0.80; at least
  20% total job time reduction, and a one-sided cap on Professional Engineer
  (PE) review time: at most a 10% increase relative to the reference
  workflow. Larger review-time savings are acceptable; the cap does not limit
  them. Operating at 48 kHz sets a 24 kHz Nyquist limit, with any 20–22 kHz
  anti-aliasing roll-off treated as an unmeasured hardware assumption to
  verify on the selected interface and contact sensor. Any adoption of an
  alternate single-batch slab geometry requires a dated preregistration
  amendment prior to casting.

## What stays private

Active ML training code, pre-publication manuscripts and raw institutional
captures stay private until review and institutional clearance. This
repository is a screening and triage reference for engineer-supervised
inspection; it is not a standalone structural safety determination.

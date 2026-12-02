# Roadmap (targets)

Targets, not commitments. Dates depend on institutional clearance and
collaborator availability.

## Near term
- Keep the `tremor_screen` reference package tested and documented.
- Publish modular benchmark, conformal-audit, and conflict-abstention code
  (16 committed verification harnesses) as institutional clearance allows.
- Academic specimen collaborations under the
  [data charter](DATA-GOVERNANCE.md): shared specimens and cross-scale
  validation between ultrasonic or coda measurements and low-cost
  audible or contact sensing.

## Field validation
- Run the pre-registered Paper 2 protocol once clearance is granted: a
  $268 commercial off-the-shelf 24-bit / 48 kHz contact stack against a
  reference impact-echo instrument on a proposed six-slab matrix, verifying
  usable passband below the 24 kHz Nyquist ceiling and locking any dated
  geometry amendment before casting.
- Evaluate against the pre-registered endpoints (contact-slab AUROC of at
  least 0.80, at least 20% total job time reduction, and PE review time
  increased by no more than 10% relative to the reference workflow, a
  one-sided cap that does not limit larger savings) and report the results whether or not they are met.

## Models
- Fine-tune a small open audio model (well under 10M parameters) and compare
  it with the transparent baseline.
- Test whether tuning for a specific site or organization improves results;
  organizations can keep private models tuned on their own data.
- Cross-material pretraining, validated for each material.

## Hardware
- Compare the low-cost contact stack with lab equipment, as pre-registered
  above.

## 12-month goals
- App and model trialled at real sites with an engineer's findings as the
  comparison.
- Open dataset of labelled taps across several materials and phone models,
  with consent from contributors.
- Published comparison against engineer findings.

## 36-month goals
- Regular use by inspection firms, municipalities and relief groups.
- Private per-organization models; other researchers building on the dataset.

**Measures:** sites and organizations using it, labelled taps contributed,
agreement with engineer findings, abstention rate, repeat use.

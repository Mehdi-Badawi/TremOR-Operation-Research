# TremOR Operation Research: Papers 1-4 (version 2) release notes

Release tag: v2.0.0. Group: TremOR Operation Research Group, Purdue University in Indianapolis. Project site: https://tremorlab.org

## What this release contains

Four retrospective studies on the public 2024 FHWA National Bridge Inventory (NBI), each with its manuscript, a recorded verification file, a standalone verifier and a BibTeX entry.

| Paper | Folder | Topic |
| --- | --- | --- |
| 1 | papers/paper-1 | Jurisdiction-clustered uncertainty sets for bridge condition ratings |
| 2 | papers/paper-2 | Lower-tail-weighted hierarchical calibration vs fixed-budget Poor-bridge screening recall |
| 3 | papers/paper-3 | Decoupled two-stage risk triage and asymmetric conformal screening |
| 4 | papers/paper-4 | Climatic distribution shift and adaptive two-stage conformal triage |

Each folder holds PAPERN_MANUSCRIPT.md, PAPERN_VERIFICATION_RESULTS.json, paperN_verify.py and CITATION.bib.

## Headline results

- Paper 1: mean worst-cell coverage 0.8036 for ownership-specific cluster calibration (M4), against 0.6998 for bridge-level ownership calibration (M2).
- Paper 2: M7c reached 60.67% Poor-bridge set recall at 87.88% mean coverage; ridge top-decile recall averaged by jurisdiction was 39.84%.
- Paper 3: Ridge top decile OR M7c recovered 65.887% of Poor bridges at a 26.798% alert rate; AND recovered 32.403% at 7.911%.
- Paper 4: under leave-one-climate-zone-out fitting M7c pooled coverage was 86.77% (87.48% in-regime) and worst-cell coverage 80.97% (83.46% in-regime); 47 of 52 jurisdictions met the 80% target.

## Verify locally

Python 3.10.7 or later, standard library only:

    cd papers/paper-1
    python3 -B paper1_verify.py

Repeat for papers 2 to 4. Each verifier checks the manuscript against its recorded results, recomputes the quantities that follow from the reported tables, and runs at integer digit caps of 4300 and 640. Pass `--input-dir DIR` to point at another copy of the files.

## Scope

Standing Rule (7): every result is retrospective benchmark evidence on recorded inventory ratings. The operational verdict for all four papers is "insufficient evidence". The results support no bridge-specific, load-posting, inspection-priority or intervention decision and are not an operational structural safety determination.

## Data availability

All analyses use public FHWA NBI records (https://www.fhwa.dot.gov/bridge/nbi.cfm). No restricted or personal data are included.

## Limits of the verifiers

The verifiers confirm that each manuscript matches its recorded verification file and that derived arithmetic (for example exact Clopper-Pearson endpoints and operating-point bounds) is consistent. They do not refit the models or reprocess raw NBI files. The recorded files carry the SHA-256 digests of the archived experiment outputs they summarize.

## License

Repository archive: Apache-2.0. Manuscript text is also posted on preprint servers under CC-BY-4.0.

## Cite

See CITATION.bib in each paper folder. Archive DOI: [Zenodo DOI TBD]. Contact: contact@tremorlab.org

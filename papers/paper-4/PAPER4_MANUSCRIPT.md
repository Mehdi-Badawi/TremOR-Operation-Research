# Climatic Distribution Shift and Adaptive Two-Stage Conformal Triage Across 52 U.S. Bridge Jurisdictions

**TremOR Operation Research Group, Purdue University in Indianapolis.** Version 2 public release. Project site: https://tremorlab.org

**Standing Rule (7) notice.** This paper reports retrospective benchmark results on public FHWA National Bridge Inventory records. It supports no bridge-specific, load-posting, inspection-priority or intervention decision, and it is not an operational structural safety determination.

    "operational_verdict": "insufficient evidence"

**Standing Rule (7) verdict: insufficient evidence. No operational use. No bridge certification. Do not use for design, rating, inspection, maintenance, or operation.**

## Abstract

Bridge agencies need to know whether historical condition-screening policies retain useful coverage and recall when the calibration data omit the climate region where the policies will be used. We analyze 1,446,549 bridge appearances from the 2024 National Bridge Inventory (NBI) across 52 U.S. jurisdictions, 4 FHWA Long-Term Pavement Performance (LTPP) climate-region labels applied as jurisdiction-level proxies, and 4 ownership classes. The paired comparison holds the evaluation cohort fixed and contrasts an in-regime fit (InRegime) with leave-one-climate-zone-out fitting (LOCZO). Pooled M4 coverage fell from 86.69% to 85.04%, and its worst-cell coverage fell from 83.84% to 79.51%. M7c fell from 87.48% to 86.77% pooled and from 83.46% to 80.97% in the worst cell. Under LOCZO, Ridge OR M7c recovered 65.26% of Poor appearances at a 29.15% alert rate, while Ridge AND M7c recovered 31.56% at a 7.79% alert rate. Standing Rule (7) yields **insufficient evidence**. 47/52 unique jurisdictions met the 80% M7c coverage target under LOCZO, with an exact two-sided 95% Clopper-Pearson interval of [0.78970, 0.96804]. The same interval has a mechanical floor on sample size. At n <= 16, clearance is impossible even with unanimous attainment. The maximum lower endpoint is 0.7941 at n = 16 and 0.8049 at n = 17, compared with a one-sided 95% lower endpoint of 0.829 at n = 16. LOCZO changes training sample size as well as geographic composition.

## Introduction

Screening a bridge inventory is a resource-allocation problem. A ranking can limit review workload, while a prediction set can surface plausible low ratings for bridges farther down the ranking. For transportation agencies, the practical question is how these tools behave when applied in jurisdictions whose exposure conditions are underrepresented in development data. Climate-region withholding offers a reproducible stress test for that question. Inventory condition ratings and jurisdiction-level climate labels support an evaluation of historical screening performance. Bridge-specific exposure, deterioration mechanisms, and the operational consequences of assigning inspection priority would require different data.

This study draws on the archived hierarchical conformal models (Track 17), online adaptation experiments (Track 19 v2), exact paired screening comparisons (Track 20 Exact v2), and climate-withholding experiment (Track 21). We compare bridge-weighted coverage and its concentration across climate-by-owner cells, quantify paired screening trade-offs, and evaluate jurisdiction attainment under the historical decision rule. The mathematical supplement establishes the conditions for a total-variation coverage bound, derives a finite-sample shrinkage risk identity, and proves the attainment feasibility threshold.

## Methods

### Outcome and evaluation cohort

The outcome was the minimum of the numeric deck, superstructure, and substructure condition ratings. Poor denotes a rating at or below 4. The common evaluation cohort followed Track 20 design eligibility, which filters structure design in addition to requiring unique, nonborder inventory records for the eligible record type and numeric component ratings. Ridge and M7c retained their respective native training and calibration eligibility. An appearance is a bridge evaluated in an archived split. Bridges and jurisdictions recur across splits. Appearance-weighted estimates count these recurrences, and attainment counts each jurisdiction once.

### Reporting groups and model strata

The jurisdiction-level proxy used Wet-Freeze, Dry-Freeze, Wet-NoFreeze, and Dry-NoFreeze, with an analyst-assigned predominant region for each jurisdiction. Oregon and Washington use coastal-majority assignments, and Alaska is assigned Dry-Freeze. Mixed jurisdictions can contain bridges in multiple actual climate regimes. Reporting ownership uses NBI item 022 codes 01 (State), 02 (County), and 03/04 (City/Local), with the remaining codes assigned to Other.

Track 17 model conditioning uses the historical strata State/NHS, Local, and Other. The exact era labels are Pre-1976 and 1976+, and the continuity labels are Simple and Continuous. Each model calibration cell combines those labels in ownership, era, continuity order. The reporting ownership classes are derived directly from the owner code. The model strata additionally reflect the historical highway-system indicator. Coverage by reporting group therefore measures a different grouping from the one used to calibrate M7c.

### Folds and climate withholding

The 10 archived partitions each began with 24 training, 12 calibration, and 16 evaluation jurisdictions. Both regimes scored the same evaluation bridges within each partition. InRegime used the archived folds for a target zone when both fitting folds represented that zone. When one fitting fold lacked the zone and the other had multiple target-zone jurisdictions, the alphabetically first was moved to the missing fold. With just one target-zone jurisdiction available outside evaluation, a separate fit was used for each target jurisdiction. The next target jurisdiction in the archived evaluation order, cycling at the end, served as donor to the missing fold. Training, calibration, and the scored jurisdiction remained disjoint for each fit. A jurisdiction could supply data for another fit and be scored by its own fit.

LOCZO removed the target zone from both fitting folds and evaluated its original held-out jurisdictions. If a remaining source zone lacked calibration representation, its alphabetically first training jurisdiction moved to calibration. Thus the comparison changes the amount and composition of training and calibration data, and some InRegime predictions use cross-fitting. The paired design identifies the observed difference between these complete protocols. It cannot isolate the effect of climate exposure or of withholding climate representation at a fixed training sample size.

### Prediction sets and alert policies

M4 fits Ridge and uses symmetric absolute-residual calibration. Each eligible calibration jurisdiction contributes its 80th-percentile residual within the relevant group. The outer finite-sample rank aggregates those jurisdiction summaries. It uses group-specific radii for supported State/NHS and Local groups and a pooled radius otherwise.

M7c fits lower and upper rating endpoints at the 10th and 90th training percentiles using cell, construction decade, and structure material. Sparse training strata back off to coarser cells and then the training pool. Within each calibration jurisdiction, the M7c score takes the maximum of the lower-side deviation divided by 2 and the upper-side deviation. The method computes the 80th-percentile score in each group and shrinks subgroup quantiles toward their jurisdiction parent with 30 pseudo-observations. A fine cell inherits from its model ownership group, and that group inherits from the jurisdiction pool. Nonpooled contributions require at least 30 records per jurisdiction, and the across-jurisdiction rank requires at least 4 contributing jurisdictions. Unsupported cells use the first eligible ancestor. The final radius is floored at zero. For a positive radius, this score expands the prediction set farther toward low ratings. The adaptation in this climate comparison is group-specific calibration and shrinkage. Track 19 separately studies sequential adaptation to past coverage, which the climate comparison did not run.

A conformal alert requires an integer Poor rating in the set. The first stage ranks bridges within jurisdiction by increasing Ridge-predicted condition and assigns a rounded-up 10% budget with fractional inclusion at boundary ties. The second stage computes the M7c alert for every evaluation bridge. Ridge OR M7c takes the maximum of the Ridge inclusion weight and the M7c alert indicator. Ridge AND M7c takes the minimum. The policy metrics use these tie-averaged weights. Both combined policies attach the M7c prediction set to every evaluated bridge, which gives them identical set coverage regardless of their alert workload. Standalone Ridge produces a score and a screening weight.

### Metrics and attainment

Pooled coverage divides covered appearances by evaluation appearances. Poor recall divides the total alerted Poor weight by Poor appearances. Alert rate divides the total alerted weight by evaluation appearances, and precision divides the alerted Poor weight by total alerted weight. Worst-cell coverage is the minimum across observed climate-by-reporting-owner cells and can refer to a different cell in each regime.

Standing Rule (7) uses exact two-sided 95% Clopper-Pearson intervals for the jurisdiction attainment proportion overall and by applicable owner within the scope evaluated. Attainment requires pooled M7c coverage of at least 80% in the group. An upper endpoint below the target triggers follow-up. All applicable lower endpoints must reach the target to clear the joint screen. Otherwise the verdict is insufficient evidence. Even unanimous attainment cannot clear the lower-endpoint criterion for n <= 16. The largest lower endpoint is 0.7941 at n = 16 and 0.8049 at n = 17. A one-sided 95% interval would give 0.829 at n = 16 with unanimous attainment. This alternative illustrates the effect of the tail allocation. The standing rule uses the two-sided interval. Exact binomial confidence coverage assumes independent Bernoulli trials with a common attainment probability. Recurring splits, geography, and common fitted models limit that interpretation, so we treat the intervals as descriptive applications of the standing rule.

## Results

### Coverage under climate withholding

| Model and regime | Pooled coverage (%) | Worst cell (%) | Wet-Freeze/County (%) |
|---|---:|---:|---:|
| M4 InRegime | 86.69 | 83.84 | 85.69 |
| M4 LOCZO | 85.04 | 79.51 | 79.51 |
| M7c InRegime | 87.48 | 83.46 | 83.58 |
| M7c LOCZO | 86.77 | 80.97 | 80.97 |

Both policies lost pooled coverage under LOCZO. M7c had a smaller observed drop and retained higher pooled and worst-cell coverage under LOCZO. The minimum shifted to Wet-Freeze/County for M4 and Wet-Freeze/County for M7c. The same-cell comparison in the table distinguishes declines within Wet-Freeze/County from changes in the identity of the minimum. This matters for targeting follow-up because a single pooled value averages over jurisdictions with different bridge counts and operating conditions.

### Screening workload

| Policy | InRegime Poor recall (%) | InRegime alert rate (%) | InRegime precision (%) | LOCZO Poor recall (%) | LOCZO alert rate (%) | LOCZO precision (%) |
|---|---:|---:|---:|---:|---:|---:|
| M4 | 55.39 | 16.52 | 27.63 | 54.01 | 16.79 | 26.52 |
| M7c | 60.71 | 24.88 | 20.11 | 59.10 | 26.93 | 18.09 |
| Ridge Top-Decile | 37.74 | 10.00 | 31.10 | 37.72 | 10.00 | 31.07 |
| Ridge OR M7c | 65.80 | 26.85 | 20.20 | 65.26 | 29.15 | 18.45 |
| Ridge AND M7c | 32.65 | 8.04 | 33.47 | 31.56 | 7.79 | 33.39 |

Under LOCZO, the union had the highest Poor recall and the largest alert workload of the tested policies. Agreement had the lowest workload and highest precision, with substantially lower recall. Union recall and alert rate are at least as high as each constituent's by construction, and agreement has the reverse ordering. The observed magnitude of the trade-off is specific to the fitted models and this evaluation cohort. The policies use different workloads, so the ranking in recall does not identify the best strategy under a common inspection budget.

### Jurisdiction attainment

Under LOCZO, 47 of 52 unique jurisdictions reached 80% M7c coverage. The two-sided 95% exact binomial interval was [0.78970, 0.96804], and Standing Rule (7) returned **insufficient evidence**. The pooled appearance coverage in the first table answers a separate question from the fraction of jurisdictions reaching the target. Joint clearance requires an adequate jurisdiction-level lower endpoint overall and in the applicable ownership groups.

### Relationship to the earlier experiments

Track 17's equal-split averages put M7b at 87.08% coverage and 55.04% Poor recall, with M7c at 87.88% and 60.67%. The comparison combines the change to the asymmetric score with the zero floor. In the alphabetical arrival replay of Track 19 v2, the online update at learning rate 0.05 moved mean set size from 2.872 to 2.806 ratings and Poor recall from 60.67% to 58.35%. It used outcomes from an arriving jurisdiction only after issuing that jurisdiction's sets. This comparison describes a feedback setting with fixed underlying training and calibration data. Track 20 Exact v2 used common evaluation eligibility and obtained equal-split mean union recall of 65.89% at 26.80% alerts and agreement recall of 32.40% at 7.91% alerts. Track 21 pools appearances and uses regime-specific refits, so the historical estimates and the climate stress test use different estimands.

## Discussion

The main reliability concern is the combination of lower coverage in specific reporting cells and the cost of recovering more Poor bridges. County bridges in Wet-Freeze deserve particular attention in interpreting the observed coverage drop. Differences in bridge age, materials, maintenance histories, inspection practices, and the availability of calibration analogues can contribute to that result. The jurisdiction climate proxy cannot identify which of those factors accounts for the drop. A comparison with bridge-level exposure and matched training sample sizes would help separate exposure assignment from model development data volume.

Prediction-set coverage concerns the recorded rating. The Poor recall results describe how an alert policy identifies contemporaneous Poor ratings. Neither measures future deterioration, structural failure probability, or the safety consequence of deferring review. Repeated evaluations and shared model fits induce dependence, and the climate-cell minimum is an observed extreme rather than a multiplicity-adjusted inference. The total-variation bound in the supplement transfers a source guarantee for a fixed fitted procedure under explicit assumptions. We did not estimate that distance or establish exchangeability for the LOCZO folds. The shrinkage theorem explains how a noisy subgroup quantile can benefit from pooling and how systematic parent mismatch can offset that benefit. It does not guarantee a coverage improvement from the implemented hierarchy.

For the tested historical cohorts, M7c had smaller pooled and worst-cell coverage declines than M4 under LOCZO. The OR and AND combinations describe distinct workload and missed-Poor trade-offs. Standing Rule (7) leaves the operational verdict at **insufficient evidence**.

## Data and reproducibility

The evidence consists of the archived result JSON and companion report for each of Track 17, Track 19 v2, Track 20 Exact v2, and Track 21. The original read-only verifier checked SHA-256 pins and recomputed manuscript values from those archives. It aggregated Track 21 per-split counts, inverted binomial tails, and checked the numerical claims in the manuscript and the mathematical supplement. The public verifier paper4_verify.py re-checks the manuscript against PAPER4_VERIFICATION_RESULTS.json and re-derives the binomial-inversion quantities. The archived screening weights are used at their stored precision. The verification covers the archived summaries and their use in this paper. The underlying bridge model fits are documented by the source archives. The formal results and assumptions are in the mathematical supplement.

Replay requires Python 3.10.7 or later with live integer digit-cap support. paper4_verify.py runs under integer digit caps of 4300 and 640. The archived source files are identified by Track number and SHA-256 digest.

    Track 17 results JSON: 48580aaef18e155a4f009a5c475f446a4411ccb5fdd59f71ffe85334c2faa516
    Track 17 report: 82936974d6e051c58081115784b6e4170ac539fca7431f5ca57bad749484b4b7
    Track 19 results JSON: 6d706d2602696b5440f829f08a6736a919035baec1fab3f73c3322aebbc17dce
    Track 19 report: 60b81ee9af1907b43b6e4a237509b1794077a39a78dcb1e8f3ec9efafe3244a8
    Track 20 results JSON: 788070fda67d90e36222be725cce2cd3e8da1a06f2aa31f2e8b3c809ce1bd6c3
    Track 20 report: ac1455d598f178fd87a06f22a88c5fcffe70145ffb06c3a3ac40c18a2c9941c5
    Track 21 results JSON: 642b2530fa01be8dd96491c64cea3c234f79441ab77954306437b95eb1d84158
    Track 21 report: 6cbd6427c248b04df550c949e23cb6aa515dd87c77048e7f5d9ebe26bb6e1bb9

## Appendix A. Mathematical supplement to Paper 4

**Standing Rule (7) verdict: insufficient evidence. No operational use. No bridge certification. Do not use for design, rating, inspection, maintenance, or operation.**

### Coverage transfer under total variation

**Theorem.** Condition on training data and any independent randomness used to
learn a measurable rating score S(x,y). Suppose m calibration observations and
a fresh source observation have exchangeable scores under the source law P
after conditioning on training. Assume the fresh source observation is
independent of calibration conditional on training, with joint feature-rating
law P, and define the target observation independently of calibration with
law Q. For target miscoverage alpha in (0,1), let
k = ceil((m+1)(1-alpha)). Let R be the k-th smallest calibration score,
using R = +infinity if k = m+1, and define C(x) = {y: S(x,y) <= R}.
For delta = sup_A |P(A)-Q(A)| over measurable events,

    Pr_Q(Y in C(X) | training) >= max(0, k/(m+1) - delta)
                               >= max(0, 1-alpha - delta).

The probability integrates over the source calibration sample and a fresh
target observation. The same transfer inequality holds for any fitted set
rule with a source coverage bound b, with b replacing k/(m+1). For covariate
shift with a common conditional rating kernel given X, delta equals the
total variation distance of the feature marginals.

**Proof.** Assign independent continuous tie breakers to the m+1 source
scores and order lexicographically by score and tie breaker. Exchangeability
makes the fresh rank uniform on {1,...,m+1}. A fresh rank at most k implies
that the fresh score is at most R, including ties, so source coverage is at
least k/(m+1). The infinity convention makes the implication valid at the
upper boundary. Given any fixed calibration realization, coverage is the
indicator of the measurable event A = {(x,y): y in C(x)}. By definition of
total variation Q(A) >= P(A)-delta. Averaging over the same calibration law
retains the inequality, and probabilities are nonnegative. This step also
proves the transfer claim for any source coverage bound b.

Under covariate shift write P(dx,dy) = P_X(dx) K(x,dy) and
Q(dx,dy) = Q_X(dx) K(x,dy) for the common kernel K. For any joint event A,
the function f_A(x) = K(x,{y: (x,y) in A}) takes values in [0,1].
The difference of the two expectations of f_A equals the integral over
t in [0,1] of P_X(f_A > t)-Q_X(f_A > t). Its absolute value is at most the
marginal total variation. Conversely, joint events of the form B times
the whole rating space realize the marginal probability differences,
proving equality. QED.

**Scope in LOCZO.** P and Q must describe the same type of observation
with the same weighting. An exchangeable analysis of jurisdiction
summaries would bound coverage of a fresh summary. That event differs
from bridge-weighted coverage of individual ratings. The P and Q in a
transfer bound must use the same fitted set rule. InRegime and LOCZO use
different training and calibration data. Their empirical difference does
not estimate delta. If the region indicator is included and source and
target have disjoint region support, its presence makes the joint total
variation equal to one and the bound vacuous. Neither score exchangeability
nor a nontrivial distance is established by the archived experiment.

### Subgroup quantile shrinkage

**Theorem.** Within a calibration jurisdiction, fix the subgroup sample
size n > 0 and a target subgroup score quantile q. Let G and H be the
subgroup and parent quantile estimates, possibly dependent, with finite
second moments. In M7c the parent can itself be a shrunken estimate.
Define A = E[(G-q)^2], B = E[(H-q)^2], D = E[(G-q)(H-q)], and
V = E[(G-H)^2]. For a fixed pseudo-count tau >= 0 put
lambda = tau/(n+tau) and S = (1-lambda)G + lambda H. Then

    E[(S-q)^2] - A = -2 lambda (A-D) + lambda^2 V.

If V > 0, strict improvement over G at positive lambda holds exactly when
A > D and lambda < 2(A-D)/V. The risk-minimizing weight on [0,1] is
(A-D)/V clipped to that interval. If V = 0, G = H almost surely and all
weights have the same risk.

**Proof.** Write S-q = (G-q) + lambda(H-G), square, and take expectations.
The cross term is 2 lambda (D-A), and the quadratic term is
lambda^2 V. At positive lambda a strict reduction is equivalent to a
negative bracket -2(A-D) + lambda V. The derivative vanishes at
(A-D)/V for V > 0, and the quadratic is strictly convex. Its minimum
on the closed interval is the projection of that stationary point.
When V = 0 the expected square of the difference is zero, which forces
the two estimators to coincide almost surely. QED.

**Variance and bias.** Let b_G = E[G]-q and b_H = E[H]-q. The shrunken
bias is (1-lambda)b_G + lambda b_H. The variance is

    (1-lambda)^2 Var(G) + lambda^2 Var(H)
         + 2 lambda (1-lambda) Cov(G,H).

These follow from linearity and the covariance identity for a linear
combination. If the parent is a fixed value h and G is unbiased with
positive variance v, the risk difference specializes to
-2 lambda v + lambda^2 (v+(h-q)^2). Thus positive shrinkage can reduce
variance risk at small weights, while a sufficiently distant parent
raises risk at a given positive weight. A parent estimated from overlapping
observations requires the covariance term. Parent quantile mismatch and
the finite-sample bias of empirical quantiles also enter the risk identity.

**Scope in M7c.** The within-jurisdiction step uses tau = 30, so the weight
depends on subgroup support. The identity holds conditional on the sample
size and makes no claim that this fixed pseudo-count is optimal.
Across-jurisdiction order statistics, sparse-cell fallback and the zero
floor are subsequent nonlinear steps. An improvement in the squared error
of a subgroup score quantile alone cannot certify bridge coverage, interval
size, or Poor recall after those steps.

### Mechanical floor for exact two-sided Clopper-Pearson clearance

**Theorem.** Under the binomial attainment model let n be the number of
eligible jurisdictions and k the number attaining the 80% coverage target.
The exact equal-tailed two-sided 95% Clopper-Pearson lower endpoint is
strictly below 0.80 for every k when 1 <= n <= 16. At n = 17, unanimous
attainment can clear the lower-endpoint criterion.

**Proof.** For k > 0 the lower endpoint L(k,n) solves
Pr_p(Bin(n,p) >= k) = 0.025 at p = L(k,n). The probability is continuous
and strictly increasing in p on (0,1). At fixed p the upper tail decreases
as k increases, so the p required to reach 0.025 increases with k.
The endpoint for k = 0 is defined to be zero. The maximum occurs at
k = n, where the upper tail is p^n and the endpoint is 0.025^(1/n).
This increases with n. The exact comparisons
(4/5)^16 > 1/40 and (4/5)^17 <= 1/40 give the first feasible n.
The maximum lower endpoint is 0.7941 at n = 16 and 0.8049 at n = 17,
rounded to four decimal places. A one-sided 95% interval instead uses
the full tail probability 0.05, giving 0.05^(1 / 16) = 0.829 to three
decimal places under unanimous attainment. Standing Rule (7) uses the
two-sided convention. With n = 0 there is no clearance evidence. QED.

**Inference and triage.** The ceiling on the maximum lower endpoint
prevents clearance in a small group even under unanimous attainment.
An upper endpoint can still support follow-up under the standing rule.
Under M7c LOCZO, 47 of 52 unique jurisdictions attained the target and
the exact two-sided 95% interval is [0.78970, 0.96804]. Its lower endpoint
fails the overall clearance criterion. This calculation is an exact
binomial inversion, with the binomial sampling interpretation depending
on independent, common-probability attainment indicators. Jurisdictions
can share fitted models and geographic effects in this experiment.

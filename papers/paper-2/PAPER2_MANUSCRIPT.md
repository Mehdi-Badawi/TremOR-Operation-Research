# Lower-Tail-Weighted Hierarchical Calibration vs Fixed-Budget Poor-Bridge Screening Recall Across 52 FHWA NBI Jurisdictions

**TremOR Operation Research Group, Purdue University in Indianapolis.** Version 2 public release. Project site: https://tremorlab.org

**Standing Rule (7) notice.** This paper reports retrospective benchmark results on public FHWA National Bridge Inventory records. It supports no bridge-specific, load-posting, inspection-priority or intervention decision, and it is not an operational structural safety determination.

    "operational_verdict": "insufficient evidence"

## Abstract

A bridge can trigger a condition alert whenever its prediction set includes a Poor rating. An inspection program with a fixed budget must also decide which alerts to serve first. Across repeated jurisdiction holdouts, asymmetric hierarchical calibration (M7c) achieved 60.67% Poor-bridge set recall and 87.88% mean coverage. Symmetric hierarchical calibration (M7b) achieved 55.04% set recall. At the jurisdiction-level decile budget, ridge recovered 39.84% of Poor bridges and the shared M7 score recovered 33.66%. Track 20 Exact reports a 24.70% alert rate and 21.56% precision for M7c, versus 10.00% and 31.40% for Ridge top-decile. Ridge recall was 37.62% pooling bridges within split (Track 20 Exact) and 39.84% averaging jurisdictions (Track 17). No finite-sample conformal theorem covers M7b or M7c as implemented. These retrospective comparisons support distinct conclusions about uncertainty sets and queue ordering.

## Study design and estimands

The FHWA National Bridge Inventory supplies a historical condition outcome: the lowest numeric deck, superstructure or substructure rating. Eligible on-structure records exclude coded border bridges and duplicate structure identifiers within jurisdiction. Poor denotes a governing rating at most four. This endpoint describes recorded condition at inventory time; it does not measure imminent failure or future deterioration.

Track 15 evaluates a single partition. Track 16 repeats training, calibration and evaluation on disjoint jurisdiction groups within each split. Track 17 reuses those partitions and the archived ridge baseline. Pennsylvania has a small denominator discrepancy across the latter archives, so exact partition matching does not establish bridge-level identity. Recurring evaluation jurisdictions preclude treating splits as independent replications.

Within each split, coverage pools held-out bridges. Set recall uses all Poor bridges as its denominator and credits a set containing any Poor rating, even when it misses the exact governing rating. Fixed-budget recall averages defined within-jurisdiction recalls after fractional allocation at cutoff ties. Split means receive equal weight. Set recall and budget recall therefore differ in both the decision rule and the weighting of bridges.

## From residual ranks to hierarchical quantiles

Track 15 holds the ridge prediction fixed. The ownership-only bridge-level calibration M2 achieved 79.61% overall coverage. M3 first estimates a residual quantile in each calibration jurisdiction and then takes a conservative cross-jurisdiction rank (84.86% coverage). M4 repeats this construction by ownership (89.07%), and M5 additionally conditions on era and continuity (87.52%). Sparse cells inherit a coarser correction. These are coverage comparisons on the original holdout.

Track 16 scales absolute residuals by a training-fitted estimate of local error magnitude before calibration, then restores the scale for each evaluation bridge. Against M4's mean cardinality of 2.7478 ratings, ownership-stratified M6a averaged 2.7089 and finer-cell M6b averaged 2.7451. Studentization can allocate width differently across bridges while preserving the ridge screening order.

Track 17 estimates lower and upper quantiles from training strata defined by ownership, era, continuity, construction decade and material, with coarser fallback. M7a pools bridge nonconformity scores. M7b shrinks within-jurisdiction group quantiles toward their parents before taking a cross-jurisdiction rank. M7c halves the lower-side score and floors its final correction at zero. A positive correction expands the lower endpoint by twice the correction and the upper endpoint by the correction. This admits low integer ratings for some bridges whose symmetric set would lie entirely above the Poor boundary.

## Held-out performance

The table reports equal-split means. Cell minimum is computed within each split over observed ownership-by-era-by-continuity cells before averaging. Size counts integer ratings per bridge.

| Model | Coverage | Cell minimum | Size | Set recall | Decile recall |
| --- | --- | --- | --- | --- | --- |
| M7a | 78.56% | 65.69% | 2.2923 | 35.91% | 33.66% |
| M7b | 87.08% | 80.43% | 2.7933 | 55.04% | 33.66% |
| M7c | 87.88% | 80.24% | 2.8723 | 60.67% | 33.66% |

Policy comparison. Track 20 Exact pools bridge counts within split. The final column uses Track 17 jurisdiction means. Both summaries then average splits equally.

| Policy | Alert rate | Precision | Pooled recall | Jurisdiction recall |
| --- | --- | --- | --- | --- |
| M7c set | 24.70% | 21.56% | 60.67% | -- |
| Ridge top-decile | 10.00% | 31.40% | 37.62% | 39.84% |

The largest change in mean coverage accompanies the move from pooled to hierarchical calibration. The further gain in Poor alerts under M7c comes with a larger mean set and a slightly lower mean cell minimum than M7b. The changed score alters the estimated correction itself, and the floor can prevent contraction. The observed difference estimates their joint effect; it cannot isolate the lower-tail weight. A wider set can make an alert easier to trigger without improving the specificity of a referral.

## Implications for inspection queues

Ridge orders bridges by predicted condition. M7 orders them by the empirical Poor proportion of the training stratum, shared by all bridges in that stratum. Calibration changes which ratings a set contains while leaving those strata, probabilities and ties fixed. The observed ridge advantage at the decile cutoff describes better concentration of Poor bridges near the head of its queue. The archives cannot identify how much of that advantage comes from ties or from differences in the scores themselves. Set cardinality measures uncertainty in rating units; an operational workload would require the fraction of bridges alerted and the resources consumed per referral.

## Standing Rule (7) and limits

The rule evaluates jurisdiction attainment of the eighty-percent coverage target for overall, State/NHS and observable Local groups using two-sided exact Clopper-Pearson intervals at the ninety-five-percent confidence level. Any upper endpoint below target flags follow-up. Clearance requires every lower endpoint to reach target. The remaining cases yield insufficient evidence. M7a was flagged on 6 splits. Every M7b and M7c split yielded insufficient evidence. Pooled coverage can be high even when a particular jurisdiction or cell falls short.

Field operational verdict: insufficient evidence. These comparisons quantify historical screening tradeoffs. Exchangeability, prospective workload and field consequences would each require separate evidence before a bridge-specific decision could follow from the reported recalls.

## Sources and reproducibility

The primary records are the archived Track 15 jurisdiction-clustered calibration, Track 16 jurisdiction cross-validation and Track 17 held-out jurisdiction coverage and Poor-bridge triage reports and their evaluation JSON files. The verification record identifies the source files, including the Track 20 Exact policy counts, by Track number and digest. paper2_verify.py checks the manuscript against PAPER2_VERIFICATION_RESULTS.json, which records those digests and every headline value. Track numbers refer to the numbered experiments in the TremOR Operation Research evaluation sequence. The proof supplement specifies the sampling units and assumptions under which a finite-sample risk bound applies.

## Appendix A. Finite-sample risk, hierarchical calibration and Poor-bridge alerts

No finite-sample conformal theorem covers M7b or M7c as implemented. Proposition B requires direct calibration of a bounded loss. Track 17 used shrinkage of jurisdiction quantiles.

### Setup and endpoint geometry

Condition on training data independent of the calibration and future units.
Fix functions L(x) <= U(x), positive tail scales a,b, and the finite rating
alphabet D. The score S(x,y)=max((L(x)-y)/a,(y-U(x))/b) induces
C_t(x) = D intersect [L(x)-a*t,U(x)+b*t], interpreted as empty when needed.
Solving the two inequalities proves the identity and nesting in t. Increasing
a expands the lower side for fixed positive t. Recalibration can change t,
so this argument gives no ordering between two fitted methods. Flooring t at
zero enlarges or preserves a given fitted set. Tail scales encode directional
tolerance; an economic loss function would also need costs for the decisions.

### Proposition A. Finite-sample rank bound

Suppose the n calibration scores and the next score are exchangeable.
For miscoverage target alpha in (0,1), take the kth smallest calibration
score with k=ceil((n+1)(1-alpha)), appending positive infinity if k=n+1.
Then P(Y_new outside C_t(X_new)) <= (n+1-k)/(n+1) <= alpha.

Proof. Break ties by independent continuous random marks. The new unit's
rank among n+1 is uniform by permutation symmetry. Whenever its rank is at
most k, its score is no larger than the selected cutoff. Dropping the marks
can only include more tied scores. The stated inequality follows. For bounded
directional miss penalties c_low,c_high, charging at most one penalty per
miss, the expected penalty is at most max(c_low,c_high)*alpha. This bound
uses the marginal miss event and need not be tight.

### Proposition B. Direct calibration of bounded cost

Let a prespecified nested grid of sets terminate at the full alphabet. For
each unit let its loss curve ell_i(t) decrease weakly, lie in [0,B], and
vanish at the terminal set. One example charges a larger cost for missing a
Poor true rating and a smaller cost for another miss. Another charges only
when an actual Poor bridge receives no Poor alert. Assume n+1 exchangeable
loss curves. For target r in [0,B], choose the first grid point satisfying

    (sum_cal ell_i(t) + B)/(n+1) <= r,

using the terminal set if infeasible. Then E ell_new(t_hat) <= r.

Proof. On all n+1 units define t_star as the first point at which their
average loss is at most r. It exists because terminal loss is zero. Replacing
the unknown loss by B majorizes the complete average at every point, hence
t_hat >= t_star even with the fallback. Monotonicity bounds the new loss
by its value at t_star. This oracle choice is permutation invariant, so its
expected new-unit loss equals its expected complete-sample average, at most
r. For cluster sampling, each curve can instead be a jurisdiction's bounded
average loss, provided whole jurisdiction curves are exchangeable and scored
with the same fixed rule. The resulting expectation weights jurisdictions
equally. The theorem concerns expectation over calibration and a future unit.
Track 17 used quantile shrinkage and cross-jurisdiction ranks; it did not
apply this bounded-loss selection criterion.

### Proposition C. Worst-cell tradeoff

For a prespecified cell g with probability p_g>0, let R_g be conditional
expected nonnegative loss and let R be its marginal expectation. Total
expectation gives R >= p_g R_g. Thus R_g <= min(B,r/p_g) if R <= r.
The bound is sharp: put loss min(B,r/p_g) throughout g and zero elsewhere.
Small cells can therefore have maximal loss under a tight marginal budget.

For a fixed partition, conditional exchangeability of scores within each
cell permits Proposition A at the cell's own sample size n_g, conditional
on cell membership and counts under iid sampling. When
alpha < 1/(n_g+1), its rank prescription returns the full alphabet. Pooling
can improve resolution, but transfers the resulting guarantee to the pool.
Cell-specific marginal bounds also do not certify simultaneous realized
coverage across a finite panel of jurisdictions.

At the jurisdiction level one may rank a common scalar summary computed
identically for each exchangeable jurisdiction. Proposition A controls the
chance that the next jurisdiction's summary exceeds the cutoff. An empirical
within-jurisdiction quantile is such a summary under that assumption; it is
not the population conditional quantile. Shrinking cell summaries toward
parents changes the ranked quantity. Applying a parent cutoff in sparse
cells requires additional assumptions to translate parent attainment into
child attainment. Neither the archived minimum over observed cells nor
averages across overlapping splits establish a distribution-free worst-cell
or bridge-specific guarantee.

### Proposition D. Screening order and set recall can vary independently

Fix an evaluation inventory with at least one Poor bridge. Write P_i for
the Poor indicator, A_i(t) for the indicator that C_t intersects the Poor
ratings, and w_i for the fraction admitted at a fixed ranking cutoff. Set
recall is sum(P_i A_i)/sum(P_i); within-jurisdiction budget recall uses
sum(P_i w_i)/sum(P_i) in each jurisdiction where defined. Changing nested
sets at fixed scores can only increase set recall as t grows and leaves every
w_i fixed. For strict increase, start with a non-Poor singleton prediction
on a Poor bridge and expand it to the full alphabet. Conversely, hold all
sets fixed and exchange the scores of a Poor and a non-Poor bridge on
opposite sides of a strict cutoff in the same jurisdiction. Set recall stays
fixed and budget recall changes. Either construction disproves any necessary
ordering of the two recalls. An alert rule that always returns the full
alphabet has perfect set recall while referring the entire inventory.

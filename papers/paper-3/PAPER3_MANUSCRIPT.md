# Decoupled Two-Stage Structural Risk Triage and Asymmetric Conformal Safety Screening Across 52 FHWA NBI Jurisdictions

**TremOR Operation Research Group, Purdue University in Indianapolis.** Version 2 public release. Project site: https://tremorlab.org

**Standing Rule (7) notice.** This paper reports retrospective benchmark results on public FHWA National Bridge Inventory records. It supports no bridge-specific, load-posting, inspection-priority or intervention decision, and it is not an operational structural safety determination.

    "operational_verdict": "insufficient evidence"

**Field/bridge operational verdict: insufficient evidence.**

## Abstract

We studied whether a budgeted Ridge ranking and an asymmetric conformal rating set can serve different roles in retrospective screening of the FHWA National Bridge Inventory (NBI). On matched held-out bridge cohorts, alerting on either signal recovered more bridges with Poor ratings than either signal alone, at the cost of reviewing more bridges. Requiring both signals reduced reviews and recall and increased observed precision. Track 20 assigns the same set to each bridge under both alert policies by design. The replay checks aggregate equality and does not reconstruct individual assignments. That design preserves the set predictor's coverage properties on a fixed population. The jurisdiction-level calibration and retrospective evaluation leave prospective bridge-level coverage and screening performance unresolved.

With at most 16 jurisdictions, even perfect attainment cannot clear 0.80. At n = 16, 0.8 raised to 16 is 0.0281 (rounded), above the 0.025 tail of the two-sided 95% interval. Smaller samples only increase this tail probability. Thus clearance is mechanically impossible until at least 17 jurisdictions. A genuinely one-sided 95% lower bound allocates 0.05 to one tail and can clear at this sample size. Every archived split yields insufficient evidence because none meets the separate upper-endpoint condition for follow-up.

## Population and design

The 10 archived splits each partitioned 52 jurisdictions into 24 training, 12 calibration, and 16 evaluation jurisdictions. Each jurisdiction appeared in evaluation 3 or 4 times.

The historical 2024 public NBI cohort contains unique, nonborder type-1 records with numeric deck, superstructure, and substructure ratings (Items 58, 59 and 60). The response is the minimum of those ratings. Poor comprises ratings 0 through 4. An M7c alert occurs when the set contains a Poor rating. Sets contain eligible integers from 0 through 9. The common cohort joins on jurisdiction and stripped structure number. The Track 16 design filter uses item 043B. The Ridge budgets are ceil(N/10) and ceil(N/20) for a jurisdiction with N bridges.

Track 17 fit the 10th and 90th conditional percentiles. Its hierarchical methods used within-jurisdiction 80th percentiles and parent shrinkage with 30 pseudo-observations. A group required 30 bridges per contributing jurisdiction and at least 4 qualifying jurisdictions. For J qualifying jurisdictions the outer rank was ceil(0.8(J+1)). M7c uses max((L-y)/2, y-U) for lower and upper estimates L and U and floors the final correction at zero. Training strata used ownership, era, continuity, construction decade, and structure material code.

The response measures recorded condition. Structural failure and future deterioration are separate outcomes. Track 16 trained the Ridge predictor and its residual-scale variant on training jurisdictions and used jurisdiction-stratified conformal corrections. Sparse strata inherited coarser distributions, and sparse calibration cells inherited parent corrections. M7b used symmetric residual scores. Both the asymmetric score and the zero floor contribute to the M7c comparison.

The empirical coverage target was 80%.

Track 20 retained each model's native training and calibration populations. It joined evaluation records by jurisdiction and stripped structure number and restricted the screening comparison to their intersection. Lower Ridge predictions rank as greater risk. Ties spanning the cutoff get a common fractional inclusion weight. OR takes every M7c alert and applies Ridge inclusion weights to the remaining bridges. AND applies Ridge inclusion weights to the M7c alerts. These are tie-averaged operating points. Each row uses pooled bridge counts within split and an equal-weight mean across splits. Lift divides within-split precision by within-split Poor prevalence before averaging. Set statistics use all common-cohort bridges, including those with neither alert. Worst-cell coverage takes the minimum among observed ownership-by-era-by-continuity cells, with Other included and empty cells omitted.

## Operating points on the common cohort

| Policy | Poor recall | Alert rate | Precision | Lift |
| --- | --- | --- | --- | --- |
| Ridge top decile | 37.623% | 10.005% | 31.398% | 3.760 |
| Ridge top twentieth | 22.851% | 5.005% | 38.050% | 4.565 |
| M7c Poor alert | 60.668% | 24.705% | 21.556% | 2.574 |
| Ridge top decile OR M7c | 65.887% | 26.798% | 21.409% | 2.556 |
| Ridge top decile AND M7c | 32.403% | 7.911% | 34.282% | 4.105 |

OR added recall and workload relative to the M7c alert, with slightly lower mean precision. AND had higher mean precision than either marginal policy and reduced recall and workload. The tighter Ridge budget had the highest observed precision among these policies. The precision ordering depends on the joint distribution of the alerts and condition labels.

The three M7c set-bearing policies each had mean overall coverage 87.880%, mean worst-cell coverage 80.240%, and mean set size 2.872 ratings. The mean number of jurisdictions at target coverage was 14.4 of 16. Worst-cell coverage ranged from 73.712% to 86.197% across splits. The field/bridge operational verdict is insufficient evidence.

### Proposition A. Recall, workload, and precision

Write N for the cohort size and P for the number of Poor bridges. For marginal policies A and B, let a and b be alert masses, t and u Poor alert masses, and f and g the respective non-Poor alert masses. Let x and y be the overlap masses among Poor and non-Poor bridges. The intervals below hold even with fractional Ridge inclusion weights.

    max(0, t+u-P) <= x <= min(t,u)
    max(0, f+g-(N-P)) <= y <= min(f,g)

Then OR recall is (t+u-x)/P and AND recall is x/P. OR recall lies between the larger marginal recall and the lesser of unity and their sum. AND recall lies between the excess of their sum over unity, floored at zero, and the smaller marginal recall. The same bounds apply to alert rates after replacing Poor masses and P by total alert masses and N. Precision bounds are obtained by evaluating the following expressions on all corners of the overlap rectangle and taking the minimum and maximum of defined values.

    precision(OR)  = (t+u-x)/(a+b-x-y)
    precision(AND) = x/(x+y)

Proof. Within each outcome class the mass in either alert cannot exceed the class size. Each intersection is contained in both marginals. Inclusion-exclusion gives the displayed intervals and recall and workload bounds. Every feasible overlap can be allocated among the disjoint portions of each outcome class, with integer overlaps when ordinary unweighted sets are required. The two outcome classes can be allocated independently. Each precision is a ratio of affine functions. Express a feasible point as a convex mixture of corners. Its ratio is an average of defined corner ratios weighted by the mixing coefficients times the corner denominators. A zero denominator implies zero numerator and contributes no weight. Thus defined extrema occur at feasible corners. For tied Ridge scores, take expectations of classwise counts over a uniformly filled boundary quota. The same identities apply to the resulting masses. This reports ratios of expected counts. When actual alert totals vary with tie resolution, mean realized precision can differ.

### Proposition B. Finite-sample retention with decoupled alerts

Let C denote the stand-alone set-valued predictor, applied to all target bridges. If a policy outputs the same C for every bridge, alerting by either signal or by both preserves every coverage indicator and cardinality. Any baseline marginal guarantee of at least one minus alpha for Pr(Y in C(X)) therefore holds for the policy under the same sampling law. The empirical minimum across any fixed collection of observed cells is identical, as are the mean set size and jurisdiction attainment on the same cohort.

Proof. Replacing only the alert map leaves each indicator of Y in C(X) and each set cardinality identical. Taking sums over any fixed cell, minima over the cells, averages across bridges, or probabilities under the same law preserves the corresponding quantities. To obtain a baseline finite-sample guarantee in ordinary split conformal prediction, condition on the proper training sample and assume exchangeability of calibration and test scores. With m calibration scores, set k to the ceiling of (m plus one) times (one minus alpha). Use the kth calibration score, or an infinite cutoff if k exceeds m. The test rank among all scores is uniform under random tie-breaking. A rank at most k implies inclusion with the weak inequality cutoff, so the inclusion probability is at least k divided by m plus one. A cutoff enlargement preserves this lower bound.

The rank guarantee is about the unit with exchangeable scores. Applying an outer rank to exchangeable, identically constructed jurisdiction summaries would bound the probability for that summary. It takes an additional argument to translate that event into a bridge-weighted marginal guarantee. Shrinkage, sparse-group fallback, heterogeneous jurisdiction sizes, jurisdiction shift, and conditioning on the alert or the Poor outcome require their own justification. The archived M7c experiment establishes empirical coverage and exact retention of assigned sets under alert recombination. A per-cell coverage floor, or a bound on the conditional probability of missing a Poor bridge, remains unestablished. An alert-dependent deployment that withholds or recalibrates sets can change the estimand and the guarantee.

## Native-cohort comparisons

Track 16 M4 provides an ownership-stratified Ridge residual baseline. Track 17 M7b and M7c use their native cohort. Each worst-cell entry averages split minima. Historical M4 Poor-alert confusion counts are unavailable.

| Model | Overall coverage | Worst cell | Mean size | Poor set recall |
| --- | --- | --- | --- | --- |
| M4 | 86.894% | 80.364% | 2.748 | Unavailable |
| M7b | 87.079% | 80.427% | 2.793 | 55.041% |
| M7c | 87.880% | 80.240% | 2.872 | 60.668% |

Jurisdiction-averaged top-decile recall was 39.844% for Track 16 Ridge and 33.655% for the Track 17 M7c training-stratum ranking.

The jurisdiction-averaged Ridge recall weights defined jurisdiction recalls equally within each split. The paired screening table weights by the number of Poor bridges. The two values describe different estimands. The M7c ranking uses the training stratum's Poor proportion and stays fixed across its symmetric and asymmetric calibrations.

## Adaptation under retrospective arrival

Track 19 held the training predictor and calibration hierarchies fixed and updated the outer quantile level after each jurisdiction, using its observed coverage relative to target. The starting level was the nominal miscoverage. Small changes can leave the finite outer rank unchanged. Alphabetical and lowest-static-coverage-first orders use the same held-out folds. The latter ranks jurisdictions using outcomes and serves as a retrospective stress scenario. Feedback assumes all outcomes for a jurisdiction arrive before the next jurisdiction is screened.

| Arrival order | Method | Coverage | Poor recall | Size | SD (pp) | Shortfall (pp) | Attainment |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Alphabetical | M7c | 87.880% | 60.668% | 2.872 | 5.293 | 0.150 | 14.400 |
| Alphabetical | ACI gamma 0.05 | 87.279% | 58.355% | 2.806 | 5.500 | 0.150 | 14.100 |
| Lowest static coverage first | M7c | 87.880% | 60.668% | 2.872 | 5.293 | 4.923 | 14.400 |
| Lowest static coverage first | ACI gamma 0.05 | 87.571% | 59.804% | 2.837 | 5.050 | 4.923 | 14.400 |

SD is the within-split population standard deviation of jurisdiction coverage. Shortfall is the maximum positive deficit below target along the cumulative bridge-weighted coverage path. Both are expressed in percentage points and averaged across splits. Attainment counts jurisdictions at target coverage. The displayed adaptive setting narrowed sets and reduced Poor recall in both arrival scenarios. It increased dispersion in alphabetical order and decreased dispersion under the adverse order. Static and adaptive peak shortfall coincide within every archived split in each order. The common starting level fixes the first arrival's deficit before feedback can act. When that deficit remains the maximum, equality follows mechanically. The observed equality does not establish invariance for new arrival paths. Track 19's cell summaries exclude Other ownership, so its cell minimum has a different population from the Track 20 headline worst cell.

## Proposition C. Pennsylvania cohort reconciliation

The archived join in Track 20 identifies the following Pennsylvania records on the Track 17 native side of the evaluation join. The Track 20 report attributes the difference to the Track 16 design filter. The evaluation JSONs identify the extra records and their design code but do not contain the allowlist. Track 17 admits qualifying records with the displayed design, and Track 20 excludes these extras from the common evaluation cohort while retaining them in its native M7c replay. The archived component order is deck, superstructure, substructure.

| Structure number | Design | Deck / super / sub | M7c cell |
| --- | --- | --- | --- |
| 000000000015269 | 19 | 7 / 6 / 7 | State/NHS Pre-1976 Simple |
| 000000000067564 | 19 | 8 / 8 / 8 | State/NHS 1976+ Simple |

| Split seed | Common count | Native count | Common covered | Native covered |
| --- | --- | --- | --- | --- |
| 2 | 19331 | 19333 | 16764 | 16766 |
| 5 | 19331 | 19333 | 17239 | 17241 |
| 8 | 19331 | 19333 | 17435 | 17437 |

Proof from the archives. Compare the Track 20 join keys and cells to the Track 17 minus Track 16 denominator map. All its nonzero entries come from Pennsylvania, with one extra State/NHS Simple bridge in each era. Subtracting these contributions restores the Track 16 denominators exactly in every held-out split, including each Pennsylvania cell. The native Pennsylvania counts and coverage hits are independently recorded in the Track 19 static M7c trajectories. The hit increase equals the number of extra records in each appearance, so both extras are covered. Both records are outside the Poor band, yielding no additional Poor denominator. Track 17 reports aggregate differences, and Track 20 provides the identity-level evidence. This is an archive reconciliation. Direct source-inventory reprocessing and the full native training dependency chains are outside this replay.

## Standing Rule (7) and limits

Standing Rule (7) uses two-sided 95% exact Clopper-Pearson intervals for jurisdiction-level attainment. With at most 16 jurisdictions, even perfect attainment cannot clear 0.80. At n = 16, 0.8 raised to 16 is 0.0281 (rounded), above the 0.025 tail of the two-sided 95% interval. Smaller samples only increase this tail probability. Thus clearance is mechanically impossible until at least 17 jurisdictions. A genuinely one-sided 95% lower bound allocates 0.05 to one tail and can clear at this sample size. Every archived split yields insufficient evidence because none meets the separate upper-endpoint condition for follow-up.

The rule considers All, State/NHS, and observable Local. An upper endpoint below the target in any stratum flags follow-up. All lower endpoints at or above the target yield the historical clearance category. The remaining case is insufficient evidence. Local denominators include only jurisdictions with observable Local records for this rule. This draft recomputes the endpoint comparisons using exact binomial tails. The intervals reproduce the archive's descriptive decision rule. Repeated jurisdictions, common training data, calibration dependence, and correlated bridge conditions limit independence-based interpretations.

Results depend on retrospective filters, a composite rating from the NBI, and historical jurisdiction partitions. Overlapping splits describe sensitivity to partition choice. Neither repeated appearances nor the pooled bridge counts support independent prospective replications. The archive provides paired summary counts and source attestations. This replay verifies identities, denominators, coverage counts, operating points, trajectory arithmetic, and the historical rule from those summaries. It does not independently reconstruct tied boundary membership, individual prediction sets, or model fits from raw records. No prospective evidence here establishes field or bridge-specific screening reliability, inspection consequences, or structural safety. The operational verdict remains insufficient evidence.

## Archive references

Track 16, Jurisdiction cross-validation. Evaluation JSON and accompanying report.

Track 17, Held-out jurisdiction coverage and Poor-bridge triage. Evaluation JSON and accompanying report.

Track 19, Online adaptive conformal coverage under jurisdiction arrival. Evaluation JSON and accompanying report.

Track 20, Exact two-stage screening. Exact evaluation JSON and accompanying report.

## Appendix A. Operating-point and coverage proofs

**Field/bridge operational verdict: insufficient evidence.**

### A. Union and intersection

Work on one fixed cohort and write A for the Ridge top-decile event, B for the M7c Poor-set event, and D for true Poor. Probabilities refer to a uniformly sampled bridge and, where needed, randomized Ridge tie resolution. Let a_E and b_E be the probabilities of A and B conditional on event E. For positive-probability E, write h_E for the conditional probability of both. Then

    max(0, a_E+b_E-1) <= h_E <= min(a_E,b_E)
    max(a_E,b_E) <= a_E+b_E-h_E <= min(1, a_E+b_E).

Proof. Conditional mass is additive over the disjoint regions A only, B only, both, and neither. Nonnegativity gives both lines. Use E equal to D for recall and the entire cohort for alert rate. The inequalities comparing each combined rate with its two marginals survive averaging over any common positive split weights. The bounds do not require conditional independence.

For precision, use unnormalized masses. Let T_A and T_B count Poor alerts, F_A and F_B count non-Poor alerts, P count Poor bridges, and Q count non-Poor bridges. Feasible overlaps x among Poor and y among non-Poor are

    x in [max(0,T_A+T_B-P), min(T_A,T_B)]
    y in [max(0,F_A+F_B-Q), min(F_A,F_B)].

The class partitions have masses (x, T_A-x, T_B-x, P-T_A-T_B+x) and the corresponding expression for non-Poor. They construct any point of the rectangle from the marginals alone. For unweighted finite cohorts use the integer lattice of the rectangle, whose corners are integers. Fractional tie-averaged masses preserve the necessary bounds. Additional rank or tie constraints can narrow the feasible region.

    p_OR  = (T_A+T_B-x)/(T_A+T_B+F_A+F_B-x-y)
    p_AND = x/(x+y).

Take the minimum and maximum over corners with positive denominators. To prove sharpness, express an interior point as a convex combination of corners. Both numerator and denominator are affine. The ratio is the convex average of corner ratios after reweighting by their denominators. At zero-denominator corners the numerator is also zero. If every corner has zero denominator, the corresponding alert has undefined precision everywhere. There is no universal precision ordering. For either fixed nonempty overlap with both a Poor and a non-Poor component, increasing the Poor overlap and holding the non-Poor overlap fixed raises AND precision and weakly lowers OR precision. Reversing which overlap increases reverses these directions.

For a Ridge cutoff tie, uniform tie allocation gives every tied bridge the same marginal inclusion probability. Since M7c membership is fixed, expected union weight is unity on B and Ridge weight off B. Expected intersection weight is Ridge weight on B and zero off B. Summing yields the exact inclusion-exclusion of expected alert and Poor-alert masses. A fixed marginal Ridge budget makes its precision a ratio with a fixed denominator. The combined policies report ratios of expected counts, and their realized denominators may vary.

### B. Preservation theorem for conformal sets

Let S be a score rule fixed by proper training. Assume the calibration and test scores, numbering m plus one, are exchangeable conditional on that training. For miscoverage alpha strictly between zero and one, take rank k equal to ceil((m plus one) times (one minus alpha)) among calibration scores. If k exceeds m, use an infinite cutoff. Include every eligible label with a score at most the cutoff. The true label must belong to the predictor's eligible support.

Proof. The rank of the test score among all m plus one scores is uniform with randomized tie-breaking. When it is at most k, the test score is at most the kth calibration score, with the infinite cutoff covering the above-support case. Thus the weak-inequality set has coverage at least k/(m plus one), which is at least one minus alpha. The score can be asymmetric. The argument uses exchangeability and the set's membership rule. Increasing a cutoff only enlarges the set. Calibration preprocessing that changes the score statistic must itself preserve the rank symmetry for the argument to apply.

Let the screening outcome H be any function of the predictor outputs or the evaluation batch. The augmented output is (H,C), where C is the original set evaluated for every bridge. Pointwise equality of C makes every coverage indicator and set size identical, path by path, regardless of dependence between H and the outcome. Summing those indicators over any prespecified, observed cell and minimizing shows exact worst-cell stability on the same cohort. The same argument covers average cardinality and attainment. The unconditional baseline finite-sample bound carries through unchanged. Conditional coverage among alert-selected bridges, guarantees for unobserved cells, and per-bridge risk statements require extra assumptions. If alerts change the cohort or sets, the indicator identity no longer applies.

In the archived M7c calibration, the outer order statistic acts on jurisdiction summaries. A rank bound would require exchangeability of the matching jurisdiction-level calibration and test summary statistics. It would pertain to those statistics. Even when dominating a within-jurisdiction quantile certifies target attainment in that jurisdiction, a jurisdiction-attainment probability and a bridge-level marginal coverage probability are distinct. Parent shrinkage and sparse support can further break an implication for the unshrunk within-jurisdiction quantile. Common-cohort invariance therefore stands independently of a nominal coverage claim for the archived procedure.

### C. Exact reconciliation of archive populations

Join by jurisdiction and stripped structure number. The Track 17 denominator map against Track 16 places all positive differences in Pennsylvania. The Track 20 identity listing gives the added records.

| Structure number | Design | Deck / super / sub | M7c cell |
| --- | --- | --- | --- |
| 000000000015269 | 19 | 7 / 6 / 7 | State/NHS Pre-1976 Simple |
| 000000000067564 | 19 | 8 / 8 / 8 | State/NHS 1976+ Simple |

Both add one to their respective cell's native count and to the State/NHS and All parent counts. Their component minima exceed the Poor threshold. Track 20 uses the intersection for all paired scoring and preserves the native-cohort M7c replay.

| Split seed | Common count | Native count | Common covered | Native covered |
| --- | --- | --- | --- | --- |
| 2 | 19331 | 19333 | 16764 | 16766 |
| 5 | 19331 | 19333 | 17239 | 17241 |
| 8 | 19331 | 19333 | 17435 | 17437 |

Proof. For every held-out jurisdiction, compare each nonempty Track 16 M4 denominator to its Track 20 common denominator. They agree. The Track 17 denominator deltas equal the multiset of cells and parent groups for the two archived keys, with the other jurisdictions unchanged. Comparing the Track 19 native M7c trajectory counts to the common-cohort counts confirms the same additions each time Pennsylvania is held out. In each appearance the native-minus-common hit count is exactly the number of extra bridges, so both extras contribute coverage. The JSONs identify the joined keys and denominator differences. The design-filter attribution comes from the Track 20 report. The allowlist itself is absent from these JSONs. Individual predictions and original inventory records were outside the replay.

### Attainment bound

Standing Rule (7) uses two-sided 95% exact Clopper-Pearson intervals for jurisdiction-level attainment. With at most 16 jurisdictions, even perfect attainment cannot clear 0.80. At n = 16, 0.8 raised to 16 is 0.0281 (rounded), above the 0.025 tail of the two-sided 95% interval. Smaller samples only increase this tail probability. Thus clearance is mechanically impossible until at least 17 jurisdictions. A genuinely one-sided 95% lower bound allocates 0.05 to one tail and can clear at this sample size. Every archived split yields insufficient evidence because none meets the separate upper-endpoint condition for follow-up.

At perfect attainment the lower endpoint solves the equation that its nth power equals the lower-tail allocation. Any missed attainment lowers that endpoint. A one-sided interval at the same nominal confidence uses the full error probability and has a different cutoff.

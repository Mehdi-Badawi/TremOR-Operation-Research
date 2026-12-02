# Jurisdiction-clustered uncertainty sets for bridge condition ratings in the FHWA National Bridge Inventory

**TremOR Operation Research Group, Purdue University in Indianapolis.** Version 2 public release. Project site: https://tremorlab.org

**Standing Rule (7) notice.** This paper reports retrospective benchmark results on public FHWA National Bridge Inventory records. It supports no bridge-specific, load-posting, inspection-priority or intervention decision, and it is not an operational structural safety determination.

    "operational_verdict": "insufficient evidence"

## Abstract

We examine whether calibration by jurisdiction can reduce ownership disparities in inventory condition prediction. Across 10 partitions of 52 jurisdictions, the ownership-calibrated cluster method raised average worst-cell coverage relative to bridge-level ownership calibration. M6b yielded smaller integer sets than M4 on only 4/10 splits. The mean paired change was -0.0027 ratings, while mean worst-cell coverage fell from 0.8036 to 0.7715. These endpoints describe prediction of recorded condition in held-out jurisdictions.

## Introduction

A bridge inventory combines large state networks with small local portfolios. A national average can give the largest networks the greatest influence precisely when an agency needs to know whether the method transfers to another jurisdiction. We compare residual pooling, calibration across jurisdictions, and local scale adjustment using the same held-out rating predictions.

## FHWA NBI ownership-gap problem

In the 2024 inventory the response is the minimum recorded deck, superstructure and substructure condition (Items 58, 59 and 60). The governing component determines the outcome. We retain unique on-structure non-border records with eligible non-culvert design and numeric ratings. State/NHS includes state owner code 1 or NHS indicator 1. Local comprises owner codes 2 through 4 with NHS indicator 0. Other contributes to overall and worst-cell coverage. The signed gap is State/NHS coverage minus Local coverage in percentage points. Attainment gives equal weight to each jurisdiction with an observable group. Coverage within a group weights each bridge equally.

## Hierarchical and studentized Mondrian algorithms

The shared ridge uses training-only scaling and encoding of age, reconstruction, geometry, truck traffic, and categorical inventory characteristics. Track 14 compares a construction-decade median (M0), pooled ridge residual calibration (M1), and bridge-level ownership by era and form calibration (M2). Track 16 uses ownership alone for its bridge-level M2. Each uses the corrected ascending residual rank for the target. A bridge-level group with fewer than 30 calibration records borrows the pooled radius.

## Cluster calibration

M3 first takes the empirical 80th percentile of absolute residuals in each calibration jurisdiction, then takes the corrected 80% rank across jurisdictions. M4 repeats this within ownership. M5 crosses ownership with the pre-1976 versus later era and simple versus continuous form. A jurisdiction contributes to a group with at least 30 records. With fewer than four qualifying jurisdictions a cell inherits ownership, then pooled calibration. Other uses the pooled radius and unknown era inherits ownership. M6a and M6b apply M4 and M5 respectively to standardized scores. An auxiliary training ridge predicts log(max(0.1, absolute in-sample residual)); its fitted log scale is capped above at 30 before exponentiation and the resulting scale floored at 0.1. Multiply the calibrated score quantile by the bridge scale. Clip symmetric intervals to the 0-9 rating support and count the enclosed integers for set size.

## Finite-sample theoretical guarantees

A corrected rank controls marginal score exceedance under exchangeability of the scored units. Using a within-jurisdiction empirical quantile as the unit score instead controls failure to attain a specified fraction of covered bridges in a new exchangeable jurisdiction. These two probabilities answer different engineering questions. Group eligibility, fallback, and the sampling unit determine where the guarantee applies. The accompanying theorem supplement gives the bounds and proofs.

## Empirical design

Each partition assigns 24 jurisdictions to fitting, 12 to calibration and 16 to evaluation. Roles are disjoint within each partition. Across the ten partitions every jurisdiction is evaluated three or four times. Each reported across-split mean weights partitions equally. The worst cell is the lowest observed bridge coverage among the prespecified ownership by era by form groups.

## Rank bounds

For n calibration scores jointly exchangeable with one test score, choose ascending calibration rank k = ceil((n+1)p), with infinity at rank n+1. Marginal miss probability is at most (n+1-k)/(n+1). For clustered calibration, let each score be the within-jurisdiction empirical p-quantile. With J exchangeable qualifying calibration jurisdictions and outer rank h = ceil((J+1)b), the probability a new qualifying jurisdiction covers less than fraction p is at most (J+1-h)/(J+1). Fix the predictor, score and cell using training data before applying either argument. The target concerns the observed inventory of a random eligible jurisdiction.

## Evidence leading to ownership calibration

Track 10 covered 166647 of 189984 superstructure ratings. After switching to governing condition and span geometry, Track 11 covered 137897 of 141086 ratings. Track 12 covered 134411 of 154690 substructure ratings in its reconstruction-age analysis. These cohorts and outcomes differ. In Track 13, training and calibrating on State/NHS gave coverage of 93.96% on State/NHS and 85.90% on Local bridges. This within-design comparison motivates ownership calibration.

## From bridge pooling to stratification

On the Track 14 v3 split, ridge calibration reduced the State-minus-Local gap from 5.59 points under pooling to 1.92 under cell calibration. The Track 15 ownership-cluster method covered 89.07% overall on this split. Its broader intervals buy coverage at the cost of precision.

## Cross-split results

Columns give mean overall coverage, mean worst-cell coverage, sample standard deviation of worst-cell coverage, signed and mean absolute ownership gaps (percentage points), and mean integer set size. Coverage and its deviation are fractions.

| Method | Overall | Worst | SD | Gap | Abs gap | Size |
| --- | --- | --- | --- | --- | --- | --- |
| M2 | 0.7816 | 0.6998 | 0.0402 | 0.1226 | 1.93 | 2.2138 |
| M3 | 0.8529 | 0.7806 | 0.0302 | 5.8823 | 5.88 | 2.6173 |
| M4 | 0.8689 | 0.8036 | 0.0344 | -1.4651 | 3.04 | 2.7478 |
| M5 | 0.8676 | 0.7939 | 0.0329 | -0.3488 | 1.94 | 2.7551 |
| M6a | 0.8630 | 0.7848 | 0.0663 | 0.6830 | 2.51 | 2.7089 |
| M6b | 0.8657 | 0.7715 | 0.0466 | 0.7662 | 1.62 | 2.7451 |

## Joint performance of M6b

M6b yielded smaller integer sets than M4 on only 4/10 splits. The mean paired change was -0.0027 ratings, while mean worst-cell coverage fell from 0.8036 to 0.7715. Worst-cell coverage reached at least 80% on 4 splits. Requiring both and at least 13 of 16 jurisdictions attaining 80% leaves seed 9. The paired results below identify where that conjunction holds. Worst values are fractions, size is M6b minus M4 in integers per bridge, and attainment counts evaluation jurisdictions.

| Seed | M4 worst | M6b worst | Size change | Attaining |
| --- | --- | --- | --- | --- |
| 0 | 0.8128 | 0.7109 | -0.1994 | 15 |
| 1 | 0.7700 | 0.7523 | -0.0980 | 12 |
| 2 | 0.8025 | 0.8074 | +0.0803 | 14 |
| 3 | 0.8037 | 0.7775 | +0.0840 | 15 |
| 4 | 0.7588 | 0.7763 | +0.0495 | 11 |
| 5 | 0.8476 | 0.8101 | +0.1247 | 16 |
| 6 | 0.7938 | 0.6808 | +0.0303 | 14 |
| 7 | 0.7590 | 0.7642 | -0.0565 | 12 |
| 8 | 0.8517 | 0.8114 | +0.0520 | 16 |
| 9 | 0.8365 | 0.8246 | -0.0939 | 16 |

## Limitations

The largest observed loss in worst-cell coverage need not correspond to the greatest residual variance. Other ownership borrows pooled calibration, so a normalized tail can shift there even when aggregate attainment is high. Scale error and changes in bridge composition are compatible with this pattern. The archive does not identify their causal contributions. Repeated evaluations share jurisdictions and training data. Binomial intervals for attainment describe a working independent-jurisdiction model within a split. Combining their denominators across splits would overstate precision. Inventory ratings and continuity codes are coarse proxies for physical condition and structural form.

## Standing Rule (7) and operational boundaries

Use the two-sided exact 95% Clopper-Pearson intervals for overall, State/NHS and observable Local jurisdiction attainment. An upper endpoint below 80% flags follow-up. All lower endpoints at or above 80% give "not flagged". Otherwise the benchmark verdict is "insufficient evidence". Empty Local groups are excluded from observable attainment. For a single-bridge decision these benchmark artifacts are "insufficient evidence". Load posting, inspection priority and intervention require bridge-specific observations and engineering assessment.

| Method | Flagged | Insufficient evidence | Not flagged |
| --- | --- | --- | --- |
| M2 | 8 | 2 | 0 |
| M3 | 2 | 8 | 0 |
| M4 | 0 | 10 | 0 |
| M5 | 0 | 10 | 0 |
| M6a | 0 | 10 | 0 |
| M6b | 0 | 10 | 0 |

Field/bridge operational verdict: insufficient evidence.

## Conclusion

Ownership-specific cluster calibration gave the highest mean worst-cell coverage of the schemes compared. Mean absolute ownership gaps were 1.93 pp for M2 and 3.04 pp for M4. Refining the strata reduced the average signed ownership gap toward zero, while normalized calibration gave little average set-size gain relative to M4. The choice of radius therefore depends on whether the benchmark prioritizes pooled efficiency, ownership disparity, or protection of the least-covered cell.

## Reproducibility

PAPER1_VERIFICATION_RESULTS.json records the source-archive digests and every headline value reported here. paper1_verify.py checks the manuscript tables against that record and recomputes the derived quantities (paired mean change, split counts and verdict totals). The replay verifies archived outputs without refitting the models. Track 14 uses the v3 archive. Track numbers refer to the numbered experiments in the TremOR Operation Research evaluation sequence.

## Appendix A. Finite-sample coverage and the effect of scaling

### Marginal coverage for a fixed score

Condition on the training data. Let the n calibration scores and the new score be jointly exchangeable. For target coverage p in (0,1), let k = ceil((n+1)p). Take the kth ascending calibration score as q, adjoining positive infinity if k=n+1. Define the prediction set by s(x,y) <= q. Under independent continuous tie breakers the new rank is uniform by permutation symmetry. Every rank at most k implies inclusion with the weak inequality, including ties. Thus miscoverage is at most (n+1-k)/(n+1), and coverage is at least k/(n+1). Without ties the rank event is exactly the coverage event, so equality holds. Intersection with the known support preserves membership of the true rating. Conditioning also on membership in a fixed Mondrian cell gives the same proof if the selected scores are exchangeable there, conditional on the count. Pooling correlated bridges from unequal jurisdictions need not satisfy this premise.

### Jurisdiction attainment

Fix a group and condition on fitting. Write m_j for its eligible count in jurisdiction j and t_j for the ceil(p m_j)th ascending score in that jurisdiction. For nonempty groups, t_j <= q if and only if at least ceil(p m_j) scores are at most q. Assume the eligible calibration jurisdictions and one new eligible jurisdiction are exchangeable as whole inventories, conditional on the number J of qualifying calibration jurisdictions. Within-jurisdiction dependence is unrestricted. Apply the preceding rank argument to their t_j at outer target b with h = ceil((J+1)b). With the infinity convention, the probability of failing empirical within-jurisdiction coverage p is at most (J+1-h)/(J+1). This is a probability over a new jurisdiction. Its uniform random bridge has marginal miscoverage at most 1-p h/(J+1), by bounding coverage below by p on attainment and zero elsewhere. Size-weighted selection of jurisdictions changes that estimand. For p=b=0.8 and J=12, h=11 and failure is bounded by 2/13. Calibration and evaluation must use the same eligibility criterion for this result.

### Hierarchy and multiplicity

For a prespecified group with sufficient support, condition on the qualification indicators and apply the jurisdiction proof to the exchangeable qualifying inventories. A parent radius controls its parent mixture under the corresponding assumptions. A minority child can have every score above that radius while the parent still attains its target. The parent theorem therefore gives no child-specific bound after fallback. Nor does applying different child radii automatically prove pooled attainment. For a fixed family of directly calibrated groups with valid individual failure bounds, the probability that any fails is bounded by their sum (capped at one), by the union bound. A guarantee for the held-out minimum would require simultaneous control or additional assumptions. Repeated partitions of a fixed inventory do not establish exchangeability with a future inventory.

### Studentization and a failure mechanism

For a fixed positive train-only scale a(x), the normalized score is |y-f(x)|/a(x). Rank validity follows from applying the same measurable map to every exchangeable unit. Radius in rating points is q a(x). In a cell with constant scale a and residual distribution function F, its coverage at that radius is exactly F(q a). More generally it is the average of the conditional residual distribution functions evaluated at q a(x). Relative to a constant radius r, newly covered cases satisfy r < |y-f(x)| <= q a(x), and lost cases satisfy q a(x) < |y-f(x)| <= r. The coverage difference is the gain probability minus the loss probability. Global set size can shrink even when losses concentrate in one cell. For a construction, let a minority fallback cell have residual r and scale so small that q a < r, while the majority determines the normalized quantile q and lies inside both intervals. All minority cases change from covered to missed. This construction establishes possibility, not the cause of a particular observed loss. A high residual variance alone does not determine the mass between the radii. The benchmark stores aggregate hits and widths, without the paired bridge-level residuals and scales needed to attribute losses to variance or scale bias.

### Paired evidence

The largest paired drop in the minimum occurs on seed 6. The minimum moves from 0.7938 to 0.6808. For the same cell (Other Pre-1976 Continuous), coverage moves from 0.8079 to 0.6808. Both procedures use their respective pooled cluster quantile for Other. This comparison therefore isolates the switch to the normalized score and its back-transformation within this cell. It does not isolate a variance effect. Across partitions M6b worst-cell coverage has sample standard deviation 0.0466, against 0.0344 for M4.

The three-way success event is the intersection of smaller mean integer set size than M4, worst-cell coverage at least 0.8, and at least 13 overall attaining jurisdictions. It holds on 1/10 splits. On the successful split the worst-cell floor is met even though M4 has higher worst-cell coverage. A smaller interval and uniform improvement in coverage are distinct endpoints.

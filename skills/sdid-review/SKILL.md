---
name: sdid-review
description: Revisar métodos, interpretação ou código que usem synthetic difference-in-differences (SDiD), verificando desenho e limites das conclusões.
---

# SDiD Review

## Core Stance

Treat synthetic difference-in-differences (SDiD) as its own panel causal estimator, not as synthetic control with a new label and not as standard DID with cosmetic weights. SDiD estimates an ATT using weighted double differences: unit weights, time weights, and a weighted two-way fixed-effects regression work together.

Use this skill to review claims, methods, diagnostics, inference, or code around SDiD. Prefer R for new analysis unless the user needs to reproduce a Stata `sdid` workflow.

Load `references/sdid-method-reference.md` when the task requires a technical critique, a referee-style review, implementation details, inference choices, covariate handling, staggered adoption, or comparison with DID/SC/ASCM/matrix completion.

## Review Workflow

1. Reconstruct the design before judging the result.
   Identify units, periods, outcome, treatment timing, block versus staggered adoption, whether treatment is absorbing, Nco, Ntr, Tpre, Tpost, pure controls, always-treated units, missingness, and the target ATT.

2. Check whether SDiD is an appropriate design.
   Ask whether the setting plausibly benefits from both features: DID-style invariance to additive unit/time shifts and SC-style weighting of comparable controls and preperiods. SDiD weakens aggregate parallel trends but does not eliminate the need for identification.

3. Audit the estimator.
   Confirm that the paper uses unit weights to balance treated and donor pre-trends with an intercept, time weights to select informative preperiods, and a weighted two-way fixed-effects regression for the ATT. Flag descriptions that treat SDiD as simple SCM, simple TWFE, or matching on levels only.

4. Demand design diagnostics.
   Look for weighted and unweighted outcome trends, prefit/balance plots, unit weight concentration, effective donor set, time weight concentration, placebo/permutation evidence, sensitivity to donor pool and preperiod choices, and comparisons with DID and SC interpreted as diagnostics rather than horse-race proof.

5. Audit inference.
   Check whether bootstrap, jackknife, or placebo inference matches the sample structure. Bootstrap and jackknife need many treated units for their asymptotic motivation; jackknife is undefined with one treated unit or one treated unit in an adoption cohort. Placebo inference is common with few treated units but relies on control-unit placebo variation and homoskedasticity across units.

6. Audit covariates.
   SDiD covariates are usually handled by residualizing the outcome, not by matching covariate means as in classic SC. Reject post-treatment controls and mediators. Check whether covariates are exogenous, observed for a balanced panel, standardized when optimized, and robust to projected versus optimized adjustment.

7. Handle staggered adoption carefully.
   SDiD for staggered adoption is not generic TWFE. It is usually implemented by cohort/adoption-date-specific block SDiD estimators, then aggregated by treated unit-period contribution. Check pure controls, cohort sizes, and adoption-specific diagnostics.

8. Keep interpretation disciplined.
   SDiD estimates an ATT for treated post-treatment cells. Event-study-style plots are descriptive unless the author builds valid resampling inference for each period. Do not infer treatment-effect dynamics from the aggregate ATT alone. Do not use ordinary weighted-regression standard errors after estimating weights as valid ATT inference.

## Output Template

For a paper or text review, use these sections unless the user asks for another format:

- Bottom line: one paragraph on whether the SDiD design is credible as presented.
- Design reconstruction: units, time, treatment timing, donor pool, estimand.
- Main threats: identification risks, design-data mismatches, and confounding shocks.
- Estimator assessment: whether SDiD was implemented and described correctly.
- Diagnostics assessment: what is shown, what is missing, and what each diagnostic implies.
- Inference assessment: whether the uncertainty method matches Ntr, Nco, Tpre, Tpost, and staggered adoption.
- Covariates and robustness: residualization, projected/optimized choices, alternative donor pools, DID/SC comparisons.
- Required fixes: concrete revisions or analyses needed before trusting the claim.

## Common Red Flags

- Unbalanced panel or unreported missingness handling.
- Always-treated units, no pure controls, or non-absorbing treatment treated as absorbing.
- Very few pretreatment periods, structural breaks in the preperiod, or a donor pool that cannot approximate treated pre-trends.
- High unit-weight or time-weight concentration without sensitivity checks.
- Claims that SDiD proves parallel trends or automatically solves endogeneity.
- Regression standard errors from the final weighted regression presented as SDiD inference.
- Bootstrap/jackknife used with too few treated units or adoption cohorts.
- Placebo inference used when controls are fewer than treated units, or without acknowledging the homoskedasticity requirement.
- Covariates affected by treatment, covariates with missingness that changes the balanced panel, or highly scaled covariates in optimized adjustment.
- Staggered adoption treated as a single TWFE-style estimate without adoption-specific construction.
- Event-study-style graphs presented as formal dynamic estimates without manual resampling inference.

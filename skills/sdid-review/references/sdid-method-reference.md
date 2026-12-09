# SDiD Method Reference

## Table of Contents

1. Estimand and data structure
2. Estimator anatomy
3. Unit and time weights
4. What SDiD borrows from DID and SC
5. Identification logic and assumptions
6. Inference choices
7. Covariates
8. Staggered adoption
9. Stata `sdid` implementation notes
10. Diagnostics for reviewing papers
11. Reviewer questions and failure modes

## 1. Estimand and Data Structure

SDiD is designed for panels with comparable units observed over time, an outcome Y_it, and a binary treatment W_it. Repeated cross-sections can supply the outcomes when aggregated to a panel of stable units, such as municipalities observed in each period. The canonical AER setup is a balanced N x T panel with block treatment assignment: control units are never treated and treated units switch on after Tpre. The target estimand is the ATT averaged over treated units and post-treatment periods.

The theoretical setup allows heterogeneous treatment effects through a model of the form `Y = L + W o tau + E`, where L is the systematic untreated outcome component and E is noise. The ATT is the average of tau_it over treated post-treatment cells.

Practical requirements to check:

- Strongly balanced panel for the variables used in estimation.
- At least two pretreatment periods; in practice, more are needed for useful pre-trend fitting.
- At least some never-treated pure control units.
- No always-treated units unless earlier pre-treatment data are added or those units are removed.
- Treatment should be absorbing in the designs covered by the standard SDiD setup.

## 2. Estimator Anatomy

SDiD can be written as a weighted two-way fixed-effects regression:

```text
min over tau, mu, alpha, beta:
  sum_i sum_t (Y_it - mu - alpha_i - beta_t - W_it tau)^2 * omega_i * lambda_t
```

The point estimate is the coefficient tau from this weighted regression after estimating unit weights omega and time weights lambda. It also has a weighted double-difference representation comparing treated-post, control-post, treated-pre, and control-pre averages.

Benchmarks:

- Standard DID uses the same two-way fixed-effects structure with uniform weights.
- Standard SC uses optimized unit weights but omits unit fixed effects and SDiD time weights.
- SDiD combines both: unit/time weights plus two-way fixed effects.

When reviewing a paper, verify that the authors know which object they are estimating: the ATT, not a generic causal effect, not necessarily a dynamic path, and not the full untreated outcome surface L.

## 3. Unit and Time Weights

Unit weights are chosen to make weighted control-unit pre-treatment trends approximately parallel to treated-unit pre-treatment trends. The optimization includes an intercept, so the target is trend similarity, not necessarily level equality. This is a key difference from classic SC, where treated and synthetic control levels and trends are expected to match more closely.

The unit-weight optimization uses nonnegative control weights that sum to one, treated units get uniform treated weights, and a regularization parameter spreads weights and helps uniqueness. In the AER implementation, the regularization scale is tied to the typical one-period pre-treatment outcome change and `(Ntr*Tpost)^(1/4)`.

Time weights are chosen using control units to make weighted pre-treatment periods informative about post-treatment periods, again allowing an intercept. Time weights let SDiD emphasize preperiods more similar to the target postperiods and can improve both bias and precision.

Review implications:

- Inspect unit weights for concentration and implausible donor reliance.
- Inspect time weights for concentration in only one or two preperiods.
- Ask whether pre-treatment fit is shown with the same weights used in estimation.
- Remember that unweighted treated/control divergence does not by itself invalidate SDiD; weighted pre-trend balance is the relevant diagnostic.

## 4. What SDiD Borrows From DID and SC

Relative to DID, SDiD weakens reliance on aggregate parallel trends by localizing comparisons to more comparable control units and preperiods. It remains DID-like because it includes unit and time fixed effects and is invariant to additive unit and time shifts.

Relative to SC, SDiD keeps synthetic weighting but does not require the treated unit to match donor units in levels. It allows constant level differences through the intercept in the weight problem and unit fixed effects in the final regression. It also adds time weights, which standard SC lacks.

The AER argument describes a double-robustness-like property: bias can be reduced when unit weighting balances the relevant latent unit factors, when time weighting balances relevant latent time factors, or when the two weighting strategies compensate for each other's failures through double differencing. This is not a license to ignore design credibility; it is a reason to inspect both unit and time balance.

## 5. Identification Logic and Assumptions

The core identifying idea is not that SDiD mechanically tests its assumptions. The identifying claim is that the weighted double-difference removes the systematic untreated outcome component sufficiently well for treated post-treatment cells.

Important assumptions and conditions:

- The donor pool and preperiods must contain enough information to approximate treated counterfactual trends.
- Treated units and postperiods should not be too dissimilar from control units and preperiods in the relevant latent factor structure.
- Noise can be serially correlated within units, but the formal theory relies on regularity and independence across units.
- Large-sample normality requires Nco and Tpre to grow, and Ntr*Tpost to grow; one of Ntr or Tpost may be fixed, but not both.
- Historical context must rule out contemporaneous shocks that differentially affect treated units at treatment time.
- Poor observed prefit is a warning sign, but good prefit is not a proof that the counterfactual is valid.

Reviewer wording: say "the weighted pre-treatment evidence is consistent with the identifying story" rather than "SDiD verifies parallel trends."

## 6. Inference Choices

Arkhangelsky et al. discuss three variance approaches: unit-level bootstrap, jackknife, and placebo/permutation-style inference.

Bootstrap:

- Resample units as clusters and recompute the full SDiD estimator, including weights.
- Natural for panel dependence within units.
- Computationally expensive, especially with covariates or many adoption cohorts.
- Asymptotic justification is most comfortable with many treated units.

Jackknife:

- Leave one unit out at a time while treating original weights as fixed in the weighted regression step.
- Much faster than bootstrap.
- Conservative in general under the AER results; exact under stronger conditions such as constant effects and predictive time weights on treated units.
- Not defined with a single treated unit, and not defined for staggered adoption if any adoption cohort has only one treated unit.

Placebo/permutation-style inference:

- Assign placebo treatment structures among control units and estimate placebo SDiD effects.
- Useful for small-Ntr cases, including one treated unit.
- Requires enough control units, specifically more controls than treated units for the Stata implementation.
- Relies on homoskedasticity across units because treated-unit noise is inferred from controls.
- It is not automatically a randomization test unless treatment assignment was random.

Implementation review:

- Stata `sdid` default `reps(50)` for bootstrap/placebo is usually too low for publication-quality uncertainty.
- Ordinary regression standard errors after `returnweights` are not valid SDiD inference because they treat estimated weights as fixed and ignore the SDiD variance theory.
- Inference for fixed effects, constants, or other regression parameters is not theoretically established in the same way as inference for the ATT.

## 7. Covariates

SDiD covariates are usually handled as outcome residualization: estimate beta, form `Y_res_it = Y_it - X_it beta_hat`, then run SDiD on residualized outcomes. This differs from classic SC covariate matching, where covariates can enter the donor-weight matching target.

Two practical approaches appear in the Stata documentation:

- `optimized`: estimate covariate coefficients inside the SDiD optimization, following the original R implementation logic. This can be computationally costly and sensitive to covariate scaling.
- `projected`: estimate outcome on covariates plus unit and time fixed effects using untreated observations (`W_it = 0`), then residualize. This follows the Kranz-style projection approach and can be faster and more stable in some cases.

Review checks:

- Covariates must be pre-treatment or exogenous time-varying variables, not mediators or post-treatment controls.
- Missing covariates can alter the balanced panel and donor pool; authors should report the resulting sample.
- Highly dispersed covariates should be standardized when using optimized adjustment.
- Authors should test sensitivity to covariate adjustment choices, especially projected versus optimized adjustment when relevant.
- If covariate-outcome relationships plausibly vary over time differently by treatment status, simple residualization may be problematic.

## 8. Staggered Adoption

Standard block SDiD does not directly handle staggered adoption as a single weighted regression. The AER appendix and Stata article describe a cohort/adoption-date strategy:

1. Identify distinct adoption dates.
2. For each adoption date, subset to pure controls and units first treated at that adoption date.
3. Run a block SDiD estimator for that adoption-specific sample.
4. Aggregate adoption-specific estimates using weights based on their treated post-treatment unit-period contribution.

Review implications:

- Check that treatment is absorbing after adoption.
- Check how pure controls are defined and whether enough pure controls exist for each cohort.
- Check whether early and late adopters are being used as controls; the Stata article's main procedure emphasizes pure controls plus each adoption cohort.
- Demand adoption-specific diagnostics, not only an aggregate ATT.
- Inference should account for the staggered construction. Bootstrap and placebo resampling should be over the original panel structure, and jackknife fails if any cohort has only one treated unit.
- If the paper wants dynamic effects, SDiD's aggregate ATT is not enough; event-study-style plots require additional construction and resampling.

## 9. Stata `sdid` Implementation Notes

Canonical syntax:

```stata
sdid depvar groupvar timevar treatment, vce(placebo|bootstrap|jackknife|noinference) [options]
```

Key options:

- `vce()` is required. Choices are `bootstrap`, `jackknife`, `placebo`, or `noinference`.
- `method(sdid|sc|did)` estimates SDiD, SC, or DID in the same framework; default is SDiD.
- `covariates(varlist, optimized)` and `covariates(varlist, projected)` implement the covariate approaches.
- `reps(#)` sets bootstrap/placebo repetitions; default 50 is usually preliminary only.
- `graph` shows trends and time weights; `g1on` adds unit-weight graph.
- `returnweights` writes omega/lambda weights back to the dataset.
- `zeta_omega()` and `zeta_lambda()` change regularization; default SDiD unit regularization follows the AER scale, while time regularization is tiny for uniqueness.

Stata-specific constraints:

- Data must be in long format with one unit-period row.
- The command infers block versus staggered adoption from treatment timing.
- Bootstrap needs more than one treated unit.
- Jackknife needs more than one treated unit in each treatment period/cohort.
- Placebo needs at least one more control than treated unit.
- If covariates are used, they must be complete in the estimation sample.

Stored results often include `e(ATT)`, `e(se)`, `e(tau)`, `e(lambda)`, `e(omega)`, `e(adoption)`, `e(beta)`, `e(series)`, `e(difference)`, `e(b)`, and `e(V)`.

## 10. Diagnostics for Reviewing Papers

Minimum expected diagnostics:

- Raw treated/control trends and weighted SDiD treated/synthetic trends.
- Unit weights, including whether a few donors dominate.
- Time weights, including whether a few preperiods dominate.
- Pre-treatment balance or fit using weighted trends.
- Sensitivity to donor pool exclusions and preperiod endpoints.
- DID and SC estimates as benchmarks, with differences interpreted substantively.
- Placebo estimates or falsification tests where feasible.
- Robustness to inference method when the sample structure permits.
- For staggered adoption, adoption-specific ATTs and diagnostics.
- For covariates, estimates with and without covariate residualization and a clear rule for covariate inclusion.

Interpret diagnostics carefully:

- A bad prefit is strong evidence against credibility.
- A good prefit supports but does not prove identification.
- A different SDiD result from DID can mean DID was biased, SDiD is extrapolating from fragile weights, or both; inspect weights and context.
- A close SDiD result to SC can be reassuring, but only if the SC donor fit is credible and the estimands are comparable.

## 11. Reviewer Questions and Failure Modes

Ask these questions in a review:

1. What is the exact ATT: treated units, post periods, and aggregation weights?
2. Is the treatment absorbing? Are there reversals, partial exposure, anticipation, or interference?
3. Are there pure controls and no always-treated units in the estimation window?
4. How many Nco, Ntr, Tpre, and Tpost are there overall and by adoption cohort?
5. Does the paper show weighted pre-treatment balance and weight concentration?
6. Are time weights substantively sensible, or do they select anomalous preperiods?
7. Are treated units outside the donor support in levels, trends, institutions, or shocks?
8. Are there contemporaneous events at treatment time that could explain the post gap?
9. Is inference valid for the number of treated units/cohorts?
10. Are covariates exogenous and handled through residualization rather than post-treatment adjustment?
11. Does the paper overclaim dynamic effects from an aggregate SDiD ATT?
12. Does code specify the VCE, repetitions, seeds, sample restrictions, and software version?

Common failure modes:

- Treating SDiD as a black-box robustness check after a weak DID.
- Reporting only the point estimate and a graph, with no weight diagnostics.
- Using a donor pool contaminated by spillovers or policy anticipation.
- Choosing the time window after seeing the result.
- Dropping missing covariate observations without explaining how the donor pool changed.
- Using `vce(noinference)` or regression SEs in a draft table as if they were final uncertainty estimates.
- Presenting placebo p-values as exact randomization p-values in observational settings.

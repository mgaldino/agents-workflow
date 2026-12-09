# Statistical Rigor

The graph must not imply more certainty, comparability, or precision than the design supports.

## Uncertainty

- Show uncertainty for estimates whenever the chart supports an inferential claim.
- State whether intervals are 95% CI, credible intervals, prediction intervals, SD, SE, or another quantity.
- Do not use significance stars by default. If the user explicitly needs them, keep them secondary to effect sizes and intervals.
- For model-based figures, identify the estimand and any covariate values used for predictions.

## Denominators and Aggregation

- Make the denominator explicit for rates, shares, percentages, and normalized indexes.
- Check whether group sizes vary enough to affect interpretation.
- Avoid comparing raw counts when exposure/population differs and a rate is the meaningful quantity.
- For historical series, note definitional breaks, boundary changes, coverage gaps, or entity changes when they affect comparability.

## Individual Data and Summaries

- Show individual observations when N is small and the points remain readable.
- For large N, use transparency, bins, hex bins, density, or summary intervals.
- Do not use bar charts for means when distribution or uncertainty is the main story.

## Axis and Scale Integrity

- Bar charts should normally start at zero.
- Lines and scatter plots may use nonzero limits when the scale is clearly labeled and not visually misleading.
- Log scales must be labeled and justified by the data-generating scale or skew.
- Avoid dual y-axes unless there is a defensible mathematical transformation.

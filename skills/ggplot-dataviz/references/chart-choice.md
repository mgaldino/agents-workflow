# Chart Choice

Start from the analytical job, not from a preferred geom.

## Decision Guide

- **Change over time**: line chart. Use points only when individual observations matter. Use small multiples when many units overlap.
- **Ranking or ordered comparison**: horizontal bar, dot plot, or lollipop. Sort by the measured value unless a substantive order matters.
- **Distribution**: histogram, density, box plot, violin, ridgeline, or jittered points. Show raw points when N is small enough.
- **Relationship between two continuous variables**: scatter plot with transparency, smoothing only when substantively justified, and clear handling of outliers.
- **Composition**: stacked bars only for a small number of categories. Prefer line/small-multiple shares over stacked area when comparisons across categories matter.
- **Before/after or treatment/control**: connected dots, slopegraph, difference plot, event-study plot, or coefficient plot depending on the estimand.
- **Model estimates**: coefficient plot or marginal-effects plot with intervals. Avoid tables disguised as unreadable charts.
- **Uncertainty**: interval plot, ribbon, fan chart, or density. State whether the interval is CI, credible interval, prediction interval, SD, or SE.
- **Geography**: map only when spatial pattern matters. Use small multiples or dot plots when the point is ranking/comparison rather than location.
- **Dense panels or many groups**: small multiples, heatmaps, or data-density-preserving displays. Avoid legends with too many categories.

## Defaults To Avoid

- Pie and donut charts unless there are very few categories and exact comparison is not needed.
- 3D, shadows, decorative gradients, and pictorial effects.
- Dual y-axes unless the relationship is mathematically constrained and clearly explained.
- Rainbow/jet palettes.
- Over-aggregated summaries that hide the core pattern.

## Before Coding

Ask:

- Compared to what?
- Is the denominator visible or documented?
- Is aggregation hiding heterogeneity?
- Would small multiples reveal more than a crowded legend?
- Does the graph support the claim the user wants to make?

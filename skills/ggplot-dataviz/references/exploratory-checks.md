# Exploratory Checks

Exploratory plots are for learning, not for publication polish. Keep them fast, honest, and labeled enough to interpret later.

## Data Sanity Checks

Before plotting, inspect:

- Variable classes and expected units.
- Missingness by key grouping variables and over time.
- Impossible dates, negative counts where impossible, percentages outside 0-100, shares outside 0-1, and duplicate IDs.
- Extreme values and whether they are true observations, coding errors, or definitional changes.
- Denominators for rates, shares, and normalized indexes.

## Useful Diagnostic Plots

- One numeric variable: histogram plus rug or density; use log scale only with a visible note.
- Numeric by group: box/violin plus jittered points when readable.
- Two numeric variables: scatter with alpha, optional facet by subgroup.
- Time series: line chart plus missingness/coverage indicator if coverage changes.
- Panel data: small multiples for representative or key units; heatmap for coverage or missingness.
- Model diagnostics: residual vs fitted, Q-Q plot, leverage/outlier checks when model assumptions require it.

## Normality and Distribution

Do not run normality checks ritualistically. Use Q-Q plots or distribution checks when the inferential method, transformation, or model assumption makes distributional shape relevant.

## Keep EDA Separate

Do not pass exploratory charts off as final figures. If an EDA plot reveals the right story, rebuild it in production mode with final labels, captions, scales, and export settings.

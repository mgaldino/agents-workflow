# Accessibility

Use color as a channel for meaning, not decoration.

## Palettes

- Use Okabe-Ito for discrete categories:
  `#E69F00`, `#56B4E9`, `#009E73`, `#F0E442`, `#0072B2`, `#D55E00`, `#CC79A7`, `#000000`.
- Use `viridis`, `magma`, `plasma`, or `cividis` for sequential/continuous scales.
- Use balanced diverging palettes only when there is a meaningful midpoint.
- Avoid rainbow/jet and red-green contrasts.

## Redundant Encoding

When color distinguishes groups, consider also using:

- `linetype` for lines.
- `shape` for points.
- direct labels for important series.
- facets or small multiples when categories are too many.

## Grayscale Robustness

Ask whether the figure remains interpretable if printed in grayscale. If not, use direct labels, linetypes, shapes, or facets.

## Legend Discipline

- Prefer direct labels when there are few lines and labels do not collide.
- Use a legend when direct labels would clutter the plot.
- Keep legend order aligned with the visual or substantive order.

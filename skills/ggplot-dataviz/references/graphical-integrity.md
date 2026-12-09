# Graphical Integrity

Use this as a Tufte-inspired critique layer. Do not turn minimalism into dogma: remove clutter, but keep elements that improve truthful interpretation.

## Eraser Test

For each label, tick, gridline, border, legend, annotation, color, or panel strip, ask:

- If erased, would the reader lose information?
- Is the same information already encoded elsewhere?
- Are two elements competing for the same job?

Remove or demote elements that do not earn their ink.

## Collision Test

For each text element, mentally draw its bounding box. Check whether another label, line, point cloud, ribbon, or panel edge collides with it.

Common fixes:

- Move prose into the caption.
- Use direct labels only for key series.
- Place event/epoch labels in a separate strip.
- Use leader lines when labels must point to data.
- Use facets when labels crowd a single panel.

## Graphical Integrity

- Check that visual proportions match numeric proportions.
- Avoid truncated bars, 3D effects, shadows, and pictorial scaling.
- Make baselines and reference lines explicit when they matter.
- Ask "compared to what?" before shipping.

## Data Density

- Do not over-aggregate away the pattern.
- Use small multiples, heatmaps, rugs, jitter, or density displays when they preserve important structure.
- Let primary data dominate; make gridlines, references, and contextual annotations visually secondary.

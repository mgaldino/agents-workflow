---
name: frontend-min
description: Criar ou ajustar interfaces web com acessibilidade e design coerente. Preservar o design existente em tarefas de manutenção.
metadata:
  short-description: Bold minimal frontend
---

# frontend-min

## When to use
Use for creating or changing a web interface. For maintenance, preserve the existing design system and scope changes to the requested behavior. Choose a new visual direction when creating a new interface or when redesign is requested.

## Quick intake (ask if unclear)
- Who is the primary user and device context?
- What is the single primary action for this screen?
- For creation/redesign, state the visual direction briefly. For maintenance, identify the affected behavior and preserve the existing theme.
- Infer the scope from the request and existing interface. Ask only if a material layout or theme decision is unresolved; an explicit redesign request already authorizes the requested redesign.

## Non-negotiables
- For creation or redesign, choose a clear visual direction. For maintenance, preserve the existing visual language.
- Preserve existing fonts during maintenance. For a new design, prefer fonts that suit the design and loading constraints; use existing or local fonts when sufficient. Ask only when a font choice introduces an unresolved licensing, privacy, or product requirement.
- No new frameworks or deps unless explicitly requested.
- Use semantic HTML with labels for inputs and visible focus states.
- Base text size >= 16px; touch targets >= 44x44px.
- Respect `prefers-reduced-motion`.
- Mobile-first; no horizontal scrolling.
- For new designs, choose color and visual texture to serve the interface. Preserve established palettes during maintenance.

## Token example for a new interface
Reuse existing design tokens when available. This example is an optional starting point for a new design; do not add or rename tokens just to match it during maintenance:

```css
:root {
  --bg: #f7f4ee;
  --fg: #1b1e21;
  --muted: #6b6f73;
  --accent: #1f5d5b;
  --border: #d5d2c9;

  --font-display: "Iowan Old Style", "Palatino Linotype", serif;
  --font-body: "Avenir Next", "Gill Sans", sans-serif;
  --fs-1: 0.85rem;
  --fs-2: 1rem;
  --fs-3: 1.25rem;
  --fs-4: 1.75rem;
  --fs-5: 2.5rem;

  --space-1: 0.5rem;
  --space-2: 0.75rem;
  --space-3: 1rem;
  --space-4: 1.5rem;
  --space-5: 2rem;

  --radius-sm: 10px;
  --radius-md: 16px;

  --dur-fast: 120ms;
  --dur-normal: 200ms;
}
```

## Theme execution for creation or requested redesign

These choices do not require changes to an existing theme during maintenance.
- Start with a one-line design intent and one "memorable element" (what users remember).
- Limit to 2 typefaces and 2-3 weights.
- Use a single accent color.
- For a requested redesign, state the intended changes briefly and implement within that scope. Ask before an additional theme change only when it exceeds the request.

## Motion
- Animate only `opacity` and `transform`.
- Reduce or remove motion under `prefers-reduced-motion`.

## Output checklist
- Explain the visual direction for creation/redesign; for maintenance, report the requested fix.
- Reuse existing tokens or define a coherent set for new design.
- Accessibility basics satisfied.
- No new deps unless requested.
- Verify the affected flow and layout at relevant viewport sizes. Once those checks pass, broaden testing only for a concrete unresolved concern.

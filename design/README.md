# d5-design

Daniel's design system for infra-pilot panel, d5 and agent-office.
One 8px spacing scale, tokens first, no decoration.

## Use
```html
<link rel="stylesheet" href="design/components.css">
<div class="d5-card"><h2 class="d5-title">Fleet</h2>
<p class="d5-muted">3 workers, 1 EUR/month</p>
<button class="d5-btn">Open fleet</button></div>
```

## Rules
- One dominant element per screen, main content above the fold
- Buttons name the exact action, each info shown once
- No KPI tiles, glow, sparkles or filler text
- References: Atlassian spacing, Carbon tokens, Apple HIG hierarchy

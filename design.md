# Design: andyaltahawisec.com

The locked system. Every Hallmark run reads this first and pages share it. Change it on purpose; the file is the rule.

## System
- Genre: modern-minimal
- Shape of the first page: Marquee Hero (Banner-height statement; the filing spec drawer above the fold)
- Theme: Terrazzo (off-white colourway)
- Axes: light/geometric-sans/warm · posture: restrained

## Tokens
`css/tokens.css` is the source of truth. The roles:
```css
:root {
  --color-paper: oklch(96% 0.009 82);  --color-paper-2: oklch(92% 0.012 82);  --color-paper-3: oklch(87.5% 0.014 80);
  --color-plate: oklch(99.5% 0.003 82);
  --color-ink: oklch(16% 0.006 60);  --color-ink-2: oklch(27% 0.006 60);  --color-muted: oklch(46% 0.01 60);  --color-rule: oklch(81% 0.012 80);
  --color-accent: oklch(53% 0.15 38);  --color-accent-ink: oklch(99.5% 0.003 82);  --color-focus: oklch(50% 0.16 38);
  --font-display: "Syne", ui-sans-serif, sans-serif;  --font-body: "Onest", ui-sans-serif, sans-serif;  --font-outlier: "JetBrains Mono", ui-monospace, monospace;
  --radius-card: 0;  --radius-pill: 0;  --rule-hair: 1px;  --rule-bar: 2px;  --shadow-card: 14px 14px 0 var(--color-paper-3);
}
```
The spacing scale, the type scale, the easings and the durations are the scaffold's and live in `tokens.css`.

## Rules of the material
- White plate cards inside a 2px ink border over the hard paper-3 offset; a linked card swaps the offset to ink on hover. Radius 0 everywhere.
- JetBrains Mono 500 only for what an instrument or a statute wrote: form codes (S-1, 10-K), CRD and docket numbers, dates, series numbers. Never a label, head or button.
- Rust (`--color-accent`) reaches a hovered code, a selected row, a hover underline and the focus ring; nothing else.
- Bands: one ink band and at most one paper-2 band per page.
- Photographs in true colour, inside cards, edge to edge with the caption beneath; type never sits on a photograph.

## Controls
- Primary: ink fill, paper text · radius 0 · 48px. On the ink band it turns plate with ink text.
- Secondary: 2px inset ink outline · same radius and height.

## Motion
- Character: calm, by the user's explicit ask (Terrazzo is still by default; waived on the record): one hero settle, one staggered `.js [data-reveal]` reveal per page, card offset-swap on hover, rust row hovers. Under reduced motion everything ends at once.

## Pages
- Hero posture per route: Banner marquee (/); every inner page is a document head (Syne h1, mono breadcrumb) over its content.
- The nav is a masthead: wordmark over a rule, links beneath, "Contact" carrying the job's action. Footer: index columns + the regulatory disclaimer + the copyright block.

## Exports
`css/tokens.css` in this project.

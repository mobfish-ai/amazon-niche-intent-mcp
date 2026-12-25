# Weekly Tri-Axial Board — method

The free weekly board (https://intent.mobfish.ai/intent/triaxial-board.html) lists Amazon search terms where three independent signals hold at once. Everything below is the full method — thresholds are published and reproducible.

## Axes

| Axis | Signal | Threshold |
|---|---|---|
| Demand | aggregated click-share of the term in the latest Amazon Brand Analytics week | ≥ 2× the week's median term share |
| Complaint | the phrase contains a defect-modifier root from our published complaint lexicon (v0.1: 84 roots; brand-name blocklist applied; token-boundary matching) | any root hit |
| Weak incumbency | few ASINs occupy the term, or no ASIN dominates it | ≤ 6 distinct occupying ASINs, or top-ASIN share < 50% |

A term is listed only when **all three** hold (the "cross"). Sort order (cross score = share × (1 − top-ASIN share)) affects display only — listing is decided solely by the thresholds.

## Sources and limits

- Source: Amazon Brand Analytics search-term reports (Search Query Performance), six-week rolling window, one category at a time.
- Delayed and aggregated by design; we never redistribute raw data rows.
- The complaint lexicon v0.1 seeds from review-mined, ABA-validated pain terms (64) plus generic defect modifiers (20); generic roots require a category context word to count (prevents brand-name false positives — e.g. "quiet" no longer matches headphones brand names).
- Known limit: the incumbency axis uses occupying-ASIN count and top-share from the same delayed source; a dedicated listing-title coverage sensor is planned.

## Maintenance

Board regenerated weekly; thresholds are versioned and changes are recorded (threshold change = a revision of a falsifiable business hypothesis, never silent).

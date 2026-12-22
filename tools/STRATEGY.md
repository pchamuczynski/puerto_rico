# Self-play strategy log

World Champion bots (level 6: 1500 simulations per role choice, 500 in the
endgame) play batches of 50 four-player games on GitHub Actions. After each
batch the results are evaluated, the five best heuristics are updated
(`tools/heuristics/vN.json`), and the next batch plays the new version
(2 seats) against the best version so far (2 seats). A quick local check
with level-3 bots (same heuristics, no search) guards against bad changes.

Raw games and summaries: `tools/results/batchNN.jsonl` / `.md`.

## Batches

A candidate is accepted when its pooled win share against the best version is
at least 2 standard errors above 50% (`tools/compare.py`), dropped when 2 below
or still unclear after 3 batches. The last 300 games confirm the final best
version against v1.


| batch | games | versions (seats) | result | best so far |
|---|---|---|---|---|
| 1 | 50 | v1 x4 | baseline self-play; winners avg 38.7 VP; 41/50 games end when colonists run out | v1 |
| 2 | 50 | v2 x2 vs v1 x2 | v2 win share 43% +-7 (not clear); v2 avoided Hacienda, took Builder more, no more large buildings; dropped | v1 |
| 3 | 50 | v3 x2 vs v1 x2 | v3 win share 58% +-7 (z +1.2), +1.1 VP; more large buildings (0.43 vs 0.25) and quarries (0.19 vs 0.05); continues | v1 |
| 4 | 50 | v3 x2 vs v1 x2 | v3 55% +-7; pooled with batch 3: 56.5% +-4.8 (z +1.4), +1.0 +-0.5 VP; continues | v1 |
| 5 | 50 | v3 x2 vs v1 x2 | v3 52% +-7; pooled 150 games: 55.0% +-3.9 (z +1.3), +0.94 +-0.43 VP (z +2.2); not accepted by the win-share rule | v1 |

## Current top 5 heuristics (v3, being tested in batches 3-4)

1. **Plan for a large building** (Guild Hall, Fortress): owning one roughly triples the win rate.
2. **Take quarries**: a large building costs 10 doubloons; quarries cut that by up to 4 (the bots almost never take them).
3. **Keep money for the large building**: value doubloons higher in the mid game.
4. **Open with a Small Market**: markets fund the large building.
5. **Skip Hacienda, Construction Hut and Large Warehouse.**

Local level-4 pre-checks vs v3: v4 (many more quarries) 48.5% +-3.1, v5 (harder large-building push) 46.5% +-3.1, v6 (coffee/tobacco engine, from the strongest correlation in batches 1-4) 40.2% +-4.5: all dropped. Correlations in the winners' games do not carry over when a bot forces them. Next: ablations of v3 (v3a weights only, v3b building preferences only).
v2's role preferences were dropped: the World Champion already searches over roles, and the biases did not help it.

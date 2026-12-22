# Self-play strategy log

World Champion bots (level 6: 1500 simulations per role choice, 500 in the
endgame) play batches of 50 four-player games on GitHub Actions. After each
batch the results are evaluated, the five best heuristics are updated
(`tools/heuristics/vN.json`), and the next batch plays the new version
(2 seats) against the best version so far (2 seats). A quick local check
with level-3 bots (same heuristics, no search) guards against bad changes.

Raw games and summaries: `tools/results/batchNN.jsonl` / `.md`.

## Batches

| batch | games | versions (seats) | result | best so far |
|---|---|---|---|---|
| 1 | 50 | v1 x4 | baseline self-play; winners avg 38.7 VP; 41/50 games end when colonists run out | v1 |
| 2 | 50 | v2 x2 vs v1 x2 | v2 21.5% vs v1 28.5% wins: v2 avoided Hacienda and took Builder more, but got no more large buildings | v1 |

## Current top 5 heuristics (v3, being tested in batch 3)

1. **Plan for a large building** (Guild Hall, Fortress): owning one roughly triples the win rate.
2. **Take quarries**: a large building costs 10 doubloons; quarries cut that by up to 4 (the bots almost never take them).
3. **Keep money for the large building**: value doubloons higher in the mid game.
4. **Open with a Small Market**: markets fund the large building.
5. **Skip Hacienda, Construction Hut and Large Warehouse.**

v2's role preferences were dropped: the World Champion already searches over roles, and the biases did not help it.

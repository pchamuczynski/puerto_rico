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

## Current top 5 heuristics (v2)

1. **Plan for a large building**: owning one raises the win rate from 16% to 44% (two: 69%). Guild Hall and Fortress are the best.
2. **Open with a Small Market**: the best first building (40% wins); markets fund the large building later.
3. **Skip Hacienda, Construction Hut and Large Warehouse**: their owners win less (14-22%).
4. **Build and trade more, settle less**: winners take Builder and Trader more often, Settler and Craftsman less.
5. **Don't open with Mayor** (17% wins as the first role); take sugar or corn as the first plantation, not indigo or coffee.

Local check, level 3, 1200 games: v2 30.1% wins vs v1 19.9% (fair share 25%).

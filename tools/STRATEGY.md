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
| 6 | 50 | v8 x2 vs v1 x2 | v8 46.0% +-6.8 (z -0.6), -0.02 +-0.66 VP; v8 was the best at level 4 (59.6%), but not yet at World Champion strength; continues | v1 |
| 7 | 50 | v8 x2 vs v1 x2 | v8 62.0% +-6.6 (z +1.8), +1.07 VP; pooled 100 games: 54.0% +-4.8 (z +0.8), +0.53 +-0.46 VP; continues | v1 |
| 8 | 50 | v8 x2 vs v1 x2 | v8 56.0% +-7.1; pooled 150 games: 54.7% +-4.0 (z +1.2), +0.54 +-0.39 VP; unclear after 3 batches, dropped (same edge as v3: about +5%, not enough to prove) | v1 |
| 9 | 50 | v9 x2 vs v1 x2 | v9 46.7% +-7.1 (z -0.5), +0.06 VP; continues | v1 |
| 10 | 50 | v9 x2 vs v1 x2 | v9 49.0% +-6.8; pooled 100 games: 47.8% +-4.9 (z -0.4), +0.16 +-0.44 VP; continues | v1 |
| 11 | 50 | v9 x2 vs v1 x2 | v9 67.0% +-6.3; pooled 150 games: 54.2% +-3.9 (z +1.1), +0.39 +-0.34 VP; unclear after 3 batches, dropped | v1 |
| 12 | 50 | v3 x2 vs v1 x2 (confirmation) | v3 51.0% +-6.8, -0.04 VP; v3 pooled 200 games: 54.0% +-3.4 (z +1.2), +0.70 +-0.36 VP | v1 |
| 13 | 50 | v3 x2 vs v1 x2 (confirmation) | v3 49.0% +-6.8, +1.28 VP; v3 pooled 250 games: 53.0% +-3.0 (z +1.0), +0.81 +-0.31 VP (z +2.6) | v1 |
| 14 | 50 | v3 x2 vs v1 x2 (confirmation) | v3 64.7% +-6.2, +1.39 VP; v3 pooled 300 games: 54.9% +-2.7 (z +1.8), +0.91 +-0.28 VP (z +3.3) | v1 |
| 15 | 50 | v3 x2 vs v1 x2 (confirmation) | v3 52.7% +-6.8, -0.26 VP; v3 pooled 350 games: 54.6% +-2.5 (z +1.8), +0.74 +-0.26 VP (z +2.8) | v1 |
| 16 | 50 | v15 x2 vs v1 x2 (confirmation) | v15 57.0% +-6.5 (z +1.1), +1.34 +-0.74 VP | v1 |
| 17 | 50 | v15 x2 vs v1 x2 (confirmation) | v15 61.7% +-6.5, +0.82 VP; v15 pooled 100 games: 59.3% +-4.6 (z +2.0), +1.08 +-0.51 VP: passes the rule, confirmation continues to batch 20 | v1 |
| 18 | 50 | v15 x2 vs v1 x2 (confirmation) | v15 60.7% +-6.6, +1.03 VP; v15 pooled 150 games: 59.8% +-3.8 (z +2.6), +1.06 +-0.40 VP | v15 |
| 19 | 50 | v15 x2 vs v1 x2 (confirmation) | v15 60.0% +-6.5, +0.92 VP; v15 pooled 200 games: 59.8% +-3.3 (z +3.0), +1.03 +-0.35 VP | v15 |
| 20 | 50 | v15 x2 vs v1 x2 (confirmation) | v15 58.7% +-6.7, +0.94 VP; **v15 final: 59.6% +-2.9 over 250 games (z +3.3), +1.01 +-0.30 VP: confirmed** | **v15** |

After batch 15 (user's decision): the remaining 250 games (batches 16-20) confirm v15, the phase-aware version of v3, against v1. The v3 run of batch 16 was cancelled before any game finished.


## Plan change after batch 11

v3, v8 and v9 each reached 54-55% over 150 games against v1 (together 54.6% +-2.4 over 450 games, z +1.9):
the large-building family has a real but small edge, about +5 points. Level-4 screening did not predict
World Champion results, and a new candidate would need about 400 games to show an edge this small, so
the remaining 450 games (batches 12-20) are the final confirmation: v3 (best World Champion record,
55.0% and +0.94 VP) against v1.

## Game phases (tools/phases.py, results in tools/results/phases.md)

Opening = rounds 1-4, final = the last 3 rounds, middle = the rest (games last 15.6 rounds on average).
The bots can now weigh every heuristic per phase (`{"opening": x, "middle": y, "final": z}` in a
heuristics file; the final rounds are measured from the bot's estimate of the game end).
Over the 600 World Champion games so far:

- Opening: Coffee Roaster (47% win rate), Tobacco Storage (40%), a quarry (37%), Small Market (30%),
  the Trader role (30%). Worst: Large Indigo Plant (21%) and indigo plantations (22%).
- Middle game: Guild Hall (62%), Wharf (56%), Residence (50%), Fortress (42%), Large Market (32%);
  selling coffee (47%) and tobacco (37%). Worst: Construction Hut (20%), Hospice (21%), Hacienda (22%);
  selling indigo or sugar.
- Final rounds: Guild Hall (54%), Fortress (46%). Worst: Craftsman and Prospector (21%), selling sugar
  (17%), and still buying small buildings such as Tobacco Storage (19%).
- Winners spend 30% more on buildings in the middle game (13.8 vs 10.6 doubloons) and sell more goods.

v15 = v3 made phase-aware along these lines; screened at level 4 against v1 and against v3.

## Result after 1000 World Champion games (v15, shipped in heuristics.json)

v15 is the strategy of all bots (every level reads `heuristics.json`). In 250 World Champion games
against the original bots (v1, neutral heuristics) it won **59.6% +-2.9** of the seats where 50% is even
(z +3.3) and scored **+1.01 +-0.30 VP** per player; every one of its five batches was between 57% and 62%.
At level 4 it won 60.4% +-1.6 over 800 games and beat v3 head to head (55.1%).
The step that made the difference was splitting the heuristics by game phase (v3, the same ideas without
phases, reached only 54.6% over 350 games).

1. **Opening (rounds 1-4):** take a quarry; buy a Small Market and a Tobacco Storage or Coffee Roaster;
   avoid an early Large Indigo Plant and more indigo plantations.
2. **Middle game:** save for a Guild Hall or Fortress - doubloons are worth most now; Wharf and Large
   Market are the best support buildings.
3. **Middle game:** sell coffee and tobacco through the Trader; skip Construction Hut, Hospice and Hacienda.
4. **Final rounds** (the game is expected to end within 3 rounds): buy and man a large building;
   quarries are no longer worth a pick.
5. **Final rounds:** prefer Builder and Captain over Craftsman and Prospector.

Turn order matters too (all 1000 games): the corn seats 3-4 win 31% and 28%, the indigo seats 1-2 only
21% and 19%. The indigo seats mostly spend their first build on an indigo plant (about 20% win rate);
a quarry is their best opening. v15 does not use the seat yet: a seat-aware opening is the next idea.

## History: top 5 heuristics of v3 (batches 3-15)

1. **Plan for a large building** (Guild Hall, Fortress): owning one roughly triples the win rate.
2. **Take quarries**: a large building costs 10 doubloons; quarries cut that by up to 4 (the bots almost never take them).
3. **Keep money for the large building**: value doubloons higher in the mid game.
4. **Open with a Small Market**: markets fund the large building.
5. **Skip Hacienda, Construction Hut and Large Warehouse.**

Local level-4 pre-checks vs v3: v4 (many more quarries) 48.5% +-3.1, v5 (harder large-building push) 46.5% +-3.1, v6 (coffee/tobacco engine, from the strongest correlation in batches 1-4) 40.2% +-4.5: all dropped. Correlations in the winners' games do not carry over when a bot forces them. Next: ablations of v3 (v3a weights only, v3b building preferences only).
v2's role preferences were dropped: the World Champion already searches over roles, and the biases did not help it.

## Level-4 screening on GitHub (400 games each, against v1)

| version | idea | win share | score margin |
|---|---|---|---|
| v3 | reference | 52.5% +-2.4 | +0.44 |
| v3a | v3 weights only | 49.1% +-2.4 | +0.07 |
| v3b | v3 building preferences only | 49.2% +-2.4 | -0.16 |
| v7 | v3 x1.5 | 54.7% +-2.4 | +0.99 |
| v8 | v3 x2 (money x1.3) | 59.6% +-2.3 | +0.96 |
| v9 | v3 + money x1.3, trading x1.15 | 59.2% +-2.4 | +0.76 |
| v10 | v3 + shipping x0.85 | 54.3% +-2.4 | +0.45 |
| v11 | v8 + trading x1.15, shipping x0.9 | 52.8% +-2.4 | +0.23 |
| v12 | v3 x2.5 | 52.5% +-2.4 | +0.49 |
| v8 recheck | v8 on new seeds (40000+) | 52.1% +-2.4 | +0.32 |
| v13 | v8 + money x1.45 | 48.7% +-2.4 | -0.05 |
| v14 | v8 without the quarry boost | 52.2% +-2.4 | +0.30 |
| v9 recheck | v9 on new seeds (40000+) | 53.1% +-2.4 | +0.45 |
| v15 | v3 made phase-aware (opening / middle / final) | 59.6% +-2.3 | +0.96 |
| v15 vs v3 | head to head (not against v1) | 55.1% +-2.3 (z +2.2) | +0.55 |
| v15 recheck | v15 on new seeds (50000+) | 61.2% +-2.3 (pooled 800 games: 60.4% +-1.6, z +6.3) | +0.83 |

Only the combination of v3's parts helps, and it was too timid: at double strength (v8) it clearly beats v1.
The v8 recheck on fresh seeds gave only 52.1%: pooled over 800 games v8 is about 55.9% +-1.7, so the first
59.6% was partly luck. No small tweak of v8 (v11, v13, v14) beats it. Level-4 edges of a few percent have not
carried over to World Champion strength so far (v3: 55% over 150 games, v8: 46% in batch 6).

## Series 2 (batches 21-40): different strategies per phase

Another 1000 World Champion games (seeds 2000+), now as a league: four versions at every table
(seats rotate), the champion v15 always among them. After every 50-game batch `tools/league.py`
compares each challenger with v15 in the same games (win % difference and VP difference, paired per game).
The weakest challenger is replaced by a refined one; a challenger becomes champion at z >= 2 over at
least 150 games. The last batches confirm the final champion head to head against v15.

New strategy knobs (ai.py): `production_weight` (value of future production, per phase),
`opening_rounds` / `final_rounds` (move the phase borders) and `by_start` (separate settings for the
indigo seats 1-2 and the corn seats 3-4).

Starting challengers:
- **v16** seat-aware opening: indigo seats value production half in the opening, skip the Large Indigo Plant,
  take Small Market + quarry; corn seats Small Market / Tobacco Storage and an early Mayor.
- **v17** coffee trading engine in the middle game (Coffee Roaster, Factory, Trader) and a shipping finish (Captain, Harbor).
- **v18** big-building race: opening 3 rounds, final 4 rounds, stronger Guild Hall / Residence, late City Hall / Customs House.

| batch | games | v15 | v16 | v17 | v18 | note |
|---|---|---|---|---|---|---|
| 21 | 50 | 30.0% | 38.0% | 14.0% | 18.0% | v17 dropped: its final-round Captain / Trader rules were ignored (see below) |

### Rule check: do the bots do what their rules say? (`tools/rulecheck.py`)

Every rule is compared with the bot's real play in the same games against a baseline
(followed / weak / ignored / rare). v15 against v1 over batches 16-20 (250 games):
22 rules followed, 9 weak, 3 ignored, 7 could never fire.
- Never fire, removed (play verified identical): Guild Hall / Fortress / large buildings in the opening
  (nobody can pay 10 doubloons by round 4), Large Market in the opening and final rounds, Small Market after the opening.
- Ignored: Trader in the opening, fewer quarries in the final rounds, no Construction Hut in the final rounds.
- Weak: all role preferences. At levels 4-6 the bot chooses its role by simulation; role_bias only
  steers the simulated players, never the real choice. New knob `search_role_weight` adds it to the
  searched choice; in v19 (weight 1) every role rule is followed (z +2.4 to +9.4 at level 4).
- The written rules said "prefer Captain in the final rounds": there was no such rule, and v15 takes Captain
  *less* than v1 late (0.58 vs 0.66). The written v15 rules now describe only what the bot really does.
- v16's seat rules work for the indigo seats (Small Market 0.96 vs 0.08, Large Indigo Plant never in the
  opening); its Mayor rule for the corn seats is ignored (a role rule).
From now on every batch summary has a rule check of each challenger against v15.

| batch | games | v15 | v16 | v18 | v19 | note |
|---|---|---|---|---|---|---|
| 22 | 50 | 21.7% | 28.7% | 22.0% | 27.7% | after 100 games: v16 33.3%, v15 25.8%, v18 20.0%; v18 dropped (5 of 8 rules ignored at World Champion level) |

v20 = v16's seat-aware opening + v19's role rules (search_role_weight 1.5), every rule the checks showed as ignored removed.
At level 4 (120 games) all its rules but two weak ones show in play.

| batch | games | v15 | v16 | v19 | v20 | note |
|---|---|---|---|---|---|---|
| 23 | 50 | 20.0% | 27.0% | 25.0% | 28.0% | after 150 games: v16 31.2% (+7.3 vs v15, z +1.3), v19 26.3% (100 g.), v15 23.9% |

Pooled rule checks: v16's indigo-seat opening is followed very clearly (Small Market 0.96 vs 0.07, never a
Large Indigo Plant), but its quarry, Small Indigo Plant and Mayor rules are ignored. v19's final-round role rules
show at World Champion level over 100 games (Builder, Prospector, Captain z >= 2.1); at 0.3 they are too small
to show in 50 games. v21 = v20 with role preferences doubled and the ignored rules removed; it replaces v19.

| batch | games | v15 | v16 | v20 | v21 | note |
|---|---|---|---|---|---|---|
| 24 | 50 | 16.0% | 24.7% | 17.7% | 41.7% | v21 +25.7 vs v15 (z +2.7, +3.4 VP) in its first batch; v16 29.6% over 200 games (z +1.6) |

With the doubled role preferences v21's final-round role rules show at World Champion level (Builder, Captain,
Craftsman, Prospector z >= 2.1). The indigo seats of v16/v20/v21 now take both Small Markets (there are only 2),
so corn seats rarely get one any more. v20 (22.8% over 100 games) dropped for v22 = v21 with search_role_weight 3.

| batch | games | v15 | v16 | v21 | v22 | note |
|---|---|---|---|---|---|---|
| 25 | 50 | 11.3% | 40.3% | 21.0% | 27.3% | **v16 new champion**: +11.9 vs v15 over 250 games (z +2.8), +1.2 VP; v21 +17.7 (z +2.9, 100 g.) but even with v16 (-1.2); v22 dropped |

From batch 26 the reference is v16. Series 2 data (250 games): middle game Fortress 55%, Guild Hall 53%,
Factory 52%, sugar weak (mills 18-20%); final rounds new production buildings / Large Market 17-19%, Settler 20%.
v23 = v16 + that building plan (middle: Factory, Fortress, no sugar; final: production counts half, no new
production buildings or Large Market); v24 = v21 + the same (v16/v23 vs v21/v24 separates it from the role rules).

| batch | games | v16 | v21 | v23 | v24 | note |
|---|---|---|---|---|---|---|
| 26 | 50 | 19.7% | 29.7% | 34.0% | 16.7% | v23 +14.3 vs v16 (z +1.4); v24 dropped. Factory and "no late production buildings" followed, Fortress rule ignored |

Corn seats lost the Small Market race to the seat-aware indigo seats and opened with a Large Indigo Plant
(235 of 300 corn seats in batches 24-26, 22% win rate; Small Market 33%). v25 = v23 + corn seats avoid it too
(they open with Small Indigo Plant / Small Market instead), Fortress rule dropped.

| batch | games | v16 | v21 | v23 | v25 | note |
|---|---|---|---|---|---|---|
| 27 | 50 | 22.7% | 27.0% | 21.7% | 28.7% | vs v16 so far: v21 +3.0 (200 g., z +0.6), v23 +6.7 (100 g., z +1.0), v25 +6.0 (50 g.); v23 dropped |

The remaining differences are a few percent: the field is narrowed so each version gets more games.
v26 = v25 + v21's role rules (the full plan: seat openings, building plan per phase, role rules).

| batch | games | v16 | v21 | v25 | v26 | note |
|---|---|---|---|---|---|---|
| 28 | 50 | 24.0% | 27.0% | 30.0% | 19.0% | v25 +6.0 vs v16 (100 g., z +0.9, +1.1 VP); v21 +3.0 (250 g.); v26 dropped (-1.8 VP) |

Role rules in every phase on top of the building plan lost VP twice (v24, v26), alone they help a little (v21).
v27 = v25 + role rules in the final rounds only (search_role_weight {"final": 1.5}).

| batch | games | v16 | v21 | v25 | v27 | note |
|---|---|---|---|---|---|---|
| 29 | 50 | 16.3% | 29.7% | 23.7% | 30.3% | v27 +14.0 vs v16 (z +1.5, +2.4 VP); v25 +6.4 over 150 g. (+1.53 +-0.53 VP); v21 +4.7 over 300 g. |

Role rules in the final rounds only (v27) work, in every phase (v24, v26) they did not. The sugar-mill rules
are ignored at World Champion level (batches 27-29): v28 = v27 without them. v21 retired (its final-round role
rules are in v27).

| batch | games | v16 | v25 | v27 | v28 | note |
|---|---|---|---|---|---|---|
| 30 | 50 | 31.7% | 20.0% | 17.7% | 30.7% | v16 wins the batch; over all games v25 +1.9 (200 g.), v27 +0.0 (100 g.) vs v16 |

After batch 30 every challenger is within noise of v16: the refinements after the seat-aware opening are worth a
few percent at most, too little for 50-game four-way batches. The rest of the series (batches 31-40, 500 games)
is a confirmation run, two seats each: v29 (= v28 without the ignored late Tobacco Storage rule; every remaining
rule has shown in play at World Champion level) against v16.

| batch | games | v29 win share | v29 VP margin | pooled | note |
|---|---|---|---|---|---|
| 31 | 50 | 53.0% | +0.29 | 53.0% +- 6.8 (even = 50%, z = +0.4) | |
| 32 | 50 | 48.0% | +0.69 | 50.5% +- 4.7 (even = 50%, z = +0.1) | |
| 33 | 50 | 54.7% | -0.30 | 51.9% +- 3.9 (even = 50%, z = +0.5) | |
| 34 | 50 | 54.3% | +1.38 | 52.5% +- 3.4 (even = 50%, z = +0.7) | |
| 35 | 50 | 57.0% | +0.03 | 53.4% +- 3.0 (even = 50%, z = +1.1) | |
| 36 | 50 | 57.0% | +1.44 | 54.0% +- 2.7 (even = 50%, z = +1.5) | |
| 37 | 50 | 53.3% | +0.36 | 53.9% +- 2.5 (even = 50%, z = +1.5) | |
| 38 | 50 | 66.0% | +1.68 | 55.4% +- 2.4 (even = 50%, z = +2.3) | |
| 39 | 50 | 48.7% | +1.05 | 54.7% +- 2.2 (even = 50%, z = +2.1) | |
| 40 | 50 | 47.0% | +0.71 | 53.9% +- 2.1 (even = 50%, z = +1.8) | |

## Result of series 2 (batches 21-40, 1000 World Champion games): v29, shipped in heuristics.json

Confirmation (batches 31-40, two seats each): v29 against v16 won **53.9% +-2.1** of the seats (z +1.8) and scored
**+0.73 +-0.21 VP** per player (z +3.5); v16 itself had beaten v15 by +11.9 points (z +2.8, 250 games).
The win share just misses the z >= 2 rule, the VP margin is clear; v29 is shipped, v16 is the fallback.
Indigo seats: v29 24.0% vs v16 20.4%, corn seats 29.9% vs 25.7%.

What each phase does now (every rule below shows in play, `tools/results/rulecheck-v29.md`, 500 games):
1. **Opening, indigo seats:** Small Market first (0.96 vs 0.07 for v15), never a Large Indigo Plant, no more indigo plantations.
2. **Opening, corn seats:** no Large Indigo Plant either (0.00 vs 0.93 for v16); Small Market or Tobacco Storage when one is left.
3. **Opening, all seats:** a quarry; Tobacco Storage or Coffee Roaster.
4. **Middle game:** Factory (0.11 vs 0.05), Guild Hall, Fortress, Large Market; fewer sugar plantations (0.82 vs 0.99); no Hacienda.
5. **Final rounds:** a manned large building; no new production building, Coffee Roaster, Large Market (0.01 vs 0.10) or Construction Hut (0.00 vs 0.13).
6. **Final rounds, roles** (searched choice, search_role_weight 1.5): Captain 0.77 vs 0.49, Builder 0.63 vs 0.42,
   Craftsman 0.20 vs 0.44, Prospector 0.16 vs 0.46.

Lessons: the seat-aware opening was the big step (v16); role rules only work when they count in the searched
choice, and only in the final rounds (in every phase, on top of the building plan, they lost VP: v24, v26);
building rules must beat the bot's production value to show at all (sugar mills never did, even at -2.5).
Still in v29 but ignored when last checked (inherited from v16): indigo-seat quarry +0.9, Small Indigo Plant -0.3,
Large Indigo Plant in the middle game -0.3; Wharf +0.6 is weak. Candidates for removal in a next round.

## Series 3 (batches 41-65, 2000 World Champion games, engine with the Hospice/University fix)

Hospice and University did not count their free colonist before `bfe797b` (San Juan went negative and the
colonist vanished at the next Mayor), so every earlier result undervalued them. Series 3 replays the tournament
on the fixed engine: batches of 80 games (20 jobs), four-way leagues against the champion v29, promotion at
z >= 2 over at least 160 paired games, the last 400 games a two-seats-each confirmation.

First challengers (all their new rules checked with rulecheck at level 3 first; University was dropped
because it is never bought, even at +2.5):
- v30: v29 without the rules ignored at World Champion level (indigo-seat quarry, Small Indigo Plant, middle-game
  Large Indigo Plant, Wharf) and without the Hospice penalty.
- v31: v30 + Hospice in the middle game.
- v32: v30 + middle-game shipping (Harbor, Wharf, Captain weight 1.25).

| batch | games | versions | winner (win %) | win % - v29 (z) | note |
|---|---|---|---|---|---|
| 41 | 80 | v29 v30 v31 v32 | v30 (33.5%) | v30 +6.7 (+0.8), v32 +1.7 (+0.2), v31 -15.8 (-2.5) | v31 bought twice the Hospices and lost 2.2 VP: dropped. v32's Harbor/Wharf rules ignored: dropped. New: v33 (no Hospice), v34 (final phase = last 4 rounds) |
| 42 | 80 | v29 v30 v33 v34 | v29 (27.3%) | v33 -1.7 (-0.2), v30 -3.1 (-0.4), v34 -4.4 (-0.6) | all within noise; v29 has the most wins but the fewest VP. v30 pooled over 160 games: +1.8 (+0.3), -0.07 VP. Same lineup again |
| 43 | 80 | v29 v30 v33 v34 | v34 (29.8%) | v34 +5.6 (+0.7), v33 +1.2 (+0.2), v30 -3.5 (-0.5) | v30 over 240 games = v29 (+0.0, +0.01 VP): the cleanup is harmless. v33/v34 over 160: +0.8 VP each (z +1.3/+1.4). New: v35 = v33+v34, v36 = v35 + corn-seat opening roles (Captain rule followed at level 4, 0.40 vs 0.71) |
| 44 | 80 | v29 v34 v35 v36 | v29 (34.8%) | v34 -11.2 (-1.4), v35 -12.3 (-1.5), v36 -15.6 (-2.0) | v29's best batch; v34 pooled over 240 games -3.3 (-0.7), +0.10 VP. Bias tweaks are at the noise floor: next, eval_weight (new) changes how the search itself judges positions: v37 production x0.8, v38 x1.25, v39 against the leader |
| 45 | 80 | v29 v37 v38 v39 | v29 (27.5%) | v39 -0.6 (-0.1), v37 -2.5 (-0.3), v38 -6.9 (-0.9) | VP: v38 (production x1.25) -1.95 (z -2.3), v39 (leader 0.8) -1.44, v37 (production x0.8) -0.53. Valuing production more is wrong; v38, v39 dropped. New: v40 money x1.25, v41 leader 0.2 |
| 46 | 80 | v29 v37 v40 v41 | v41 (31.7%) | v41 +10.6 (+1.4), v40 +9.4 (+1.2), v37 -4.2 (-0.6) | first good batch: VP v41 +1.73 (z +2.2), v40 +1.70 (z +1.8). v37 over 160 games -3.3, +0.11 VP: dropped. New: v42 = v40 + v41 |
| 47 | 80 | v29 v40 v41 v42 | v42 (36.0%) | v42 +13.1 (+1.6), v40 +4.4 (+0.6), v41 -9.2 (-1.4) | v40 over 160: +6.9 (+1.3), +1.02 VP (z +1.7). v41 over 160: +0.7, +0.35 VP: dropped. New: v43 money x1.5 |
| 48 | 80 | v29 v40 v42 v43 | v42 (30.0%) | v42 +1.9 (+0.2), v40 -6.9 (-0.9), v43 -7.5 (-1.0) | back to the noise: v40 over 240 +2.3 (+0.5), +0.42 VP; v42 over 160 +7.5 (+1.3), +0.38 VP; v43 (money x1.5) dropped. From batch 49 on: duplicate deals (every 4 consecutive games share the plantation deck, versions rotated through the seats) to take the deal luck out of the comparison. New: v44 goods x1.3 |
| 49 | 80 (dup) | v29 v40 v42 v44 | v29 (34.8%) | v42 -12.3 (-1.6), v44 -13.1 (-1.7), v40 -13.8 (-1.8) | eval weights do not help: v40 over 320 games -1.7 (-0.4), +0.04 VP; v42 over 240 +0.9, 0.00 VP; v44 (goods) -1.3 VP. All dropped. Next: the search also chooses the buildings (search_builds, new; at level 4 it buys Hacienda/Hut/Hospice more, Small Market less, VP even over 96 games): v45 every phase, v46 after the opening, v47 final rounds |
| 50 | 80 (dup) | v29 v45 v46 v47 | v29 (27.5%) | v46 -1.2 (-0.2), v45 -4.4 (-0.6), v47 -4.4 (-0.6) | searched buildings change the purchases (v45: Small Market 0.26 vs 0.53, Hacienda 0.64 vs 0.46) but not the result (-0.3 to -0.6 VP): dropped. Next: search settings (same number of simulations): v48 exploration x0.5, v49 x2, v50 10% random rollout moves |
| 51 | 80 (dup) | v29 v48 v49 v50 | v50 (35.8%) | v50 +15.2 (+2.0), v48 +4.0 (+0.5), v49 -1.7 (-0.3) | first clear signal: v50 (10% random moves in the simulated games) +2.17 VP (z +2.9). Exploration x0.5 -0.57 VP, x2 -1.43 VP: dropped. Next: v51 20%, v52 5% |
| 52 | 80 (dup) | v29 v50 v51 v52 | v51 (41.7%) | v51 +33.1 (+4.9), v50 +21.9 (+3.4), v52 +10.8 (+1.9) | VP over v29: 20% random rollout moves +4.45, 10% +3.59, 5% +2.31 - more is better so far. **v50 promoted** (160 games: +18.5 points, z +3.7, +2.88 VP); reference from batch 53: v50. Next: v51 20%, v53 30%, v54 45% |

Why random rollout moves help: the search judges each role by simulated games in which every player follows the
heuristic policy. With no randomness those games are nearly deterministic, so the search optimises against one
predicted line of play and over-trusts it; random moves spread the simulated futures and favour choices that
are good against many replies.

| batch | games | versions (reference v50) | winner (win %) | win % - v50 (z) | note |
|---|---|---|---|---|---|
| 53 | 80 (dup) | v50 v51 v53 v54 | v53 (31.7%) | v53 (30%) +15.6 (+2.2), v51 (20%) +14.4 (+2.0), v54 (45%) +5.8 (+0.9) | VP over v50: 30% +2.48, 20% +1.95, 45% +1.40: the best amount is 20-30%. **v51 promoted** (over v50 in batches 52-53, 160 games: +12.8 points, z +2.2, +1.41 VP); reference from batch 54: v51. Next: v53 30%, v55 = v51 + searched builds after the opening, v56 = v51 + exploration x0.5 |
| 54 | 80 (dup) | v51 v53 v55 v56 | v53 (30.1%) | v53 +7.9 (+1.0), v56 +2.9 (+0.4), v55 +0.4 (+0.1) | v53 (30%) over v51 in 160 games: +4.6 (+0.8), +0.71 VP - not yet. Searched builds (v55) and exploration x0.5 (v56) even again: dropped. Next: randomness only for the opponents (rollout_epsilon_self, new): v57 opponents 30% / self 5%, v58 opponents 20% / self 0% |
| 55 | 80 (dup) | v51 v53 v57 v58 | v57 (33.5%) | v57 +9.6 (+1.2), v53 -0.4 (-0.1), v58 -5.0 (-0.7) | v57 (opponents 30%, self 5%) +0.89 VP; v58 (opponents 20%, self 0%) -0.06 VP; v53 (30% for all) over 240 games = v51 (+2.9, +0.22 VP): dropped. Next: v59 40/10, v60 30/15 |
| 56 | 80 (dup) | v51 v57 v59 v60 | v60 (31.2%) | v60 +12.5 (+1.6), v59 +8.8 (+1.2), v57 +3.8 (+0.5) | all three beat v51 on VP (+1.77, +1.30, +1.23). v57 over 160: +6.7 (+1.3), +1.06 VP (z +2.0). Same lineup again |
| 57 | 80 (dup) | v51 v57 v59 v60 | v59 (33.3%) | v59 +11.9 (+1.5), v57 +2.5 (+0.4), v60 -0.2 (-0.0) | over 55-57: v59 (40/10) 160 games +10.3 (z +1.9), +1.21 VP (z +2.4); v57 240 games +5.3 (+1.3); v60 160 +6.1 (+1.2): dropped. Next: v61 50/10 |
| 58 | 80 (dup) | v51 v57 v59 v61 | v59 (30.8%) | v59 +17.3 (+2.5), v57 +16.7 (+2.5), v61 +11.9 (+1.8) | **v59 promoted** (over v51 in batches 55-58, 240 games: +12.6 points, z +3.0, +1.41 VP, z +3.4): in the simulated games the opponents make a random move 40% of the time, the bot itself 10%. Reference from batch 59: v59. Next: v61 50/10, v62 without searched role rules, v63 final phase = last 4 rounds |

| batch | games | versions (reference v59) | winner (win %) | win % - v59 (z) | note |
|---|---|---|---|---|---|
| 59 | 80 (dup) | v59 v61 v62 v63 | v61 (28.1%) | v61 +3.8 (+0.5), v63 +0.6 (+0.1), v62 -1.9 (-0.3) | all even with v59; v61 (50/10) over 160 games -0.8, +0.13 VP. Same lineup for the last exploration batch |
| 60 | 80 (dup) | v59 v61 v62 v63 | v62 (34.4%) | v62 +1.2 (+0.1), v63 -14.4 (-1.9), v61 -19.4 (-2.8) | over 59-60 (160 games): v62 -0.3, +0.39 VP (the searched final-round role rules neither help nor hurt: kept); v63 -6.9 (-1.3); v61 -7.8 (-1.5). v59 stays champion |

Confirmation (batches 61-65, 400 games, duplicate deals): v59 against v29, two seats each.

| batch | games | v59 win share (batch) | v59 VP margin (batch) | v59 win share (pooled) | note |
|---|---|---|---|---|---|
| 61 | 80 | 79.2% | +4.71 | 79.2% +- 4.3 (even = 50%, z = +6.8) | |
| 62 | 80 | 83.8% | +4.55 | 81.5% +- 2.9 (even = 50%, z = +10.8) | |
| 63 | 80 | 84.2% | +4.98 | 82.4% +- 2.4 (even = 50%, z = +13.7) | |
| 64 | 80 | 72.5% | +4.31 | 79.9% +- 2.1 (even = 50%, z = +13.9) | |
| 65 | 80 | 76.5% | +4.28 | 79.2% +- 2.0 (even = 50%, z = +15.0) | |

## Result of series 3 (batches 41-65, 2000 World Champion games): v59, shipped in heuristics.json

Confirmation (batches 61-65, 400 games, duplicate deals, two seats each): v59 against v29 won **79.2% +-2.0** of the
seats (z +15.0) and scored **+4.57 +-0.24 VP** per player; indigo seats 32.6% vs 8.5%, corn seats 46.6% vs 12.2%.
Every batch agreed (72.5-84.2%). Level 5 (48 local games): 74% (z +4.2), +2.9 VP; level 4 (96 games): even.

Champions: v29 -> v50 (10% random moves in the simulated games, +2.9 VP over v29) -> v51 (20%, +1.4 VP over v50)
-> v59 (opponents 40%, the bot itself 10%, +1.4 VP over v51).

What v59 is: v29's rules without the four that were ignored at World Champion level (indigo-seat quarry, Small
Indigo Plant, middle-game Large Indigo Plant, Wharf) and without the Hospice penalty, plus two search settings,
`rollout_epsilon` 0.4 and `rollout_epsilon_self` 0.1. Before, every simulated game assumed all players follow the
heuristic policy exactly, so the search optimised against one predicted line of play; now the opponents of the
simulation are unpredictable and the search prefers choices that work against many replies.

How it plays differently (per player, confirmation games, v59 vs v29): 14.65 vs 12.82 building VP, 3.18 vs 1.41
large-building bonus VP, 20.66 vs 19.69 shipping VP; more Captain (2.84 vs 2.44) and Mayor (2.64 vs 2.23), less
Craftsman (1.99 vs 2.25) and Prospector (1.61 vs 1.98).

What did not work (all measured against the champion of the time):
- Hospice now that it works (v31): -15.8 points, the bot that bought twice the Hospices lost; avoiding it (v33) even.
- Middle-game shipping buildings (v32): ignored at World Champion level.
- Longer final phase (v34, v63), corn-seat opening roles (v36): even or worse.
- Search evaluation weights (eval_weight, new): production x1.25 -2.0 VP, x0.8 even; money x1.25 even over 320 games;
  goods x1.3, leader/average opponent weighting: even or worse.
- Searched building choice (search_builds, new): changes the purchases (fewer Small Markets, more Hacienda), not the
  result, with and without random rollout moves.
- Exploration x0.5 / x2: even / -1.4 VP. 30% or 50% random moves: no better than 20% or 40/10.
- Without the searched final-round role rules (v62): even, so they are kept.

Tools added in series 3: duplicate deals (`--duplicate`, `"duplicate": true` in batch.json), and heuristics keys
`eval_weight`, `search_builds`/`build_search_share`, `exploration_scale`, `rollout_epsilon`, `rollout_epsilon_self`
(all neutral when unset; seeded play checked identical after each change).
Reports: `tools/results/phases-series3.md` (2000 games), `league-confirmation-series3.md`, `rulecheck-v59.md`.
Note: v59's inherited building/plantation rules were last rule-checked under v29's search; with the new search
the indigo-seat quarry rule even reversed (more quarries, 0.53 vs 0.37) - worth a fresh rule check against a
neutral bot in a next round.

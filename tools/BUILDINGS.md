# Buildings: when to buy them and when not to

Based on 4000 World Champion (level 6) games with 4 players: series 3 (batches 41–65, games with the
Hospice fix) and, as a cross-check, series 1–2 (batches 1–40). The tests that changed one building rule
on its own (STRATEGY.md) are also used.

Phases: opening = rounds 1–4, final = the last 3 rounds, middle = the rest. A typical game is 15–16 rounds.

**How to read the numbers.** "Win %" is the win share of players who bought the building in that phase,
compared with all players who bought anything in the same phase (25% in the opening and middle, 27% in
the final rounds). |z| ≥ 2 is a clear signal. These numbers are correlations, not causes. Above all, the
10-doubloon buildings are bought by players who are already ahead.

## The list

| Building | Cost / VP | Best time to buy | No sense when | Evidence (series 3) |
|---|---|---|---|---|
| **Small Indigo Plant** | 1 / 1 | Round 1–2, almost always (100% of players). Late game as a cheap 1 VP. | You have no indigo plantation and don't plan to take one. | Opening even (25%); final 43%, z +2.8 (cheap VP) |
| **Small Sugar Mill** | 2 / 1 | Opening, only if you already have a sugar plantation. | Middle and final rounds; without sugar; once you own the Large Sugar Mill. | Opening 25%; middle 23%, z −1.5 |
| **Large Indigo Plant** | 3 / 2 | Middle game, only with 2–3 indigo plantations that are already manned. | Opening (the bot has a −0.6 rule); corn seats; final rounds. | Below average in all phases: opening 22%, middle 23% (z −3.1) |
| **Large Sugar Mill** | 4 / 2 | Rarely. Middle game with 3 sugar plantations. | **Opening: the worst opening buy** (21%, z −4.6). Prefer tobacco or coffee. | Middle 23%, z −2.0 |
| **Tobacco Storage** | 5 / 3 | **Opening (rounds 3–4)** or early middle game, with tobacco plantations. | Final rounds: too late to pay back. | Opening 31% (z +4.2); middle 27% (z +2.8); final 20% (z −4.2) |
| **Coffee Roaster** | 6 / 3 | **Opening and middle game: the best production building.** | Final rounds. | Opening 43% (z +7.2); middle 31% (z +8.0); final 22% (z −3.1) |
| **Small Market** | 1 / 1 | **Round 1–2 only.** | Any time after the opening (series 1–2: 12% win share when bought in the middle game). | Opening 26% (series 1–2: 28%, z +4.3) |
| **Hacienda** | 2 / 1 | Practically never. At most in the opening, if you have nothing better for 2. | Middle and final rounds. | Opening 25%; middle 22% (z −3.6). The bot avoids it (−0.7). |
| **Construction Hut** | 2 / 1 | Practically never. | **Always, especially in the middle game** (20%, z −5.0: the worst purchase). | Opening 23%; final 21%. The bot avoids it (−0.6 / −2.0 in the final rounds). |
| **Small Warehouse** | 3 / 1 | Opening or middle game, once you make more goods than you can ship. | Final rounds. | Opening 29% (z +2.2); middle 26%; final 22% (z −2.4) |
| **Hospice** | 4 / 2 | Only in the opening, and only if it is spare money. | Middle and final rounds. | Opening 28% (not significant); middle 23% (z −2.6); final 23% (z −3.2). Test v31 (buy more Hospices) lost 2.5 VP. |
| **Office** | 5 / 2 | Neutral: when you sell the same good as your neighbours. | Without a Trader plan. Its 2 VP for 5 is a poor price. | Middle 23%, final 26%: no signal |
| **Large Market** | 5 / 2 | **Middle game, for a selling (Trader) game.** | Final rounds: few sales left. | Middle 31% (z +3.1; series 1–2: z +4.1); final 22% |
| **Large Warehouse** | 6 / 2 | Rare. Middle game, if you hold 2 kinds of goods in big amounts. | Final rounds; a Small Warehouse is usually enough. | 4% buy it; middle 33% (z +2.3); final 24%. The bot has a −0.3 rule. |
| **Factory** | 7 / 3 | **Middle game, if you make 3 or more kinds of goods.** | With 1–2 kinds; final rounds. | Middle 36% (z +7.6); final 26% (even) |
| **University** | 8 / 3 | Practically never: it pays only for buildings you build after it. | Almost always. Even with a +2.5 rule the bot did not buy it. | 1% buy it; final 27%, even |
| **Harbor** | 8 / 3 | Middle game, if you ship every Captain phase (several corn or indigo plantations). | Final rounds: too few loadings left to earn back 8 doubloons. | Middle 29% (z +1.8); final 26% |
| **Wharf** | 9 / 3 | Middle game, for a shipping game with a lot of goods. | Final rounds; a small-production game. | Middle 32% (z +3.2; series 1–2: 44%, z +6.3); final 30% |
| **Guild Hall** | 10 / 4 | **Middle game: the strongest building.** Pays most with 2 large production buildings. | You own few production buildings, or can't put a colonist on it by the end. | Middle 58% (z +21.5); final 50% (z +10.9) |
| **Fortress** | 10 / 4 | **Middle game**, with a big colonist count (about 20 colonists = +6). | You won't be able to man it. | Middle 53% (z +14.9); final 45% (z +9.3) |
| **City Hall** | 10 / 4 | **Final rounds**, when you own many violet buildings. | Few violet buildings. | Middle 43%; final 52% (z +8.9) |
| **Customs House** | 10 / 4 | Middle game or final rounds, for a shipping game (20+ shipping VP = +5). | Little shipping. | 39–40% (z +2.8 / +4.2) |
| **Residence** | 10 / 4 | Middle game or final rounds, with 10–12 plantations or quarries. | 9 or fewer plantations: then it is only +4. | 38% in both phases (z +3.5) |

Every large (10-doubloon) building counts only if a colonist is on it when the game ends. Its bonus is
lost without one, and it is then worse than a Coffee Roaster.

## Rules of thumb

1. **Opening:** Small Indigo Plant and Small Market in round 1–2, then Tobacco Storage or Coffee
   Roaster. Do not buy the Large Sugar Mill, Large Indigo Plant or Construction Hut.
2. **Middle game:** Coffee Roaster or Factory to make money, Large Market if you sell, Wharf or Harbor if
   you ship. Then save for a Guild Hall or Fortress. Skip Hacienda, Construction Hut and Hospice.
3. **Final rounds:** no new production building (Tobacco Storage, Coffee Roaster) and no Large Market or
   warehouse: they won't pay back. Buy VP: a large building you can man (City Hall works well here),
   otherwise any building with the most VP for your money, including a 1-doubloon Small Indigo Plant.

## Raw numbers (series 3, 2000 games, 8000 players)

Owned = share of players who owned it at the end. Win = win share of its owners. When = average point
of the game it was bought (0 = start, 1 = end). Phase cells: players who bought it in that phase, their
win share and z. In brackets: fewer than 30 players.

| Building | Owned | Win | When | Opening | Middle | Final |
|---|---|---|---|---|---|---|
| Small Indigo Plant | 100% | 25% | 0.18 | 6973 25% z-0.8 | 935 26% z+0.9 | 58 43% z+2.8 |
| Tobacco Storage | 73% | 27% | 0.54 | 876 31% z+4.2 | 4314 27% z+2.8 | 676 20% z-4.2 |
| Small Market | 50% | 26% | 0.08 | 4000 26% z+1.6 | (0) | (0) |
| Large Indigo Plant | 50% | 23% | 0.40 | 435 22% z-1.6 | 3526 23% z-3.1 | 35 26% z-0.2 |
| Small Sugar Mill | 50% | 24% | 0.27 | 2664 25% z-0.1 | 1262 23% z-1.5 | 65 19% z-1.5 |
| Large Sugar Mill | 50% | 22% | 0.35 | 2119 21% z-4.6 | 1691 23% z-2.0 | 173 21% z-1.8 |
| Coffee Roaster | 49% | 31% | 0.60 | 294 43% z+7.2 | 2879 31% z+8.0 | 729 22% z-3.1 |
| Hacienda | 48% | 23% | 0.41 | 1569 25% z+0.2 | 2061 22% z-3.6 | 243 22% z-1.8 |
| Small Warehouse | 46% | 26% | 0.58 | 529 29% z+2.2 | 2696 26% z+0.8 | 477 22% z-2.4 |
| Hospice | 45% | 23% | 0.73 | 196 28% z+0.9 | 2208 23% z-2.6 | 1189 23% z-3.2 |
| Large Market | 27% | 27% | 0.31 | 1602 26% z+1.0 | 468 31% z+3.1 | 129 22% z-1.2 |
| Construction Hut | 24% | 20% | 0.48 | 331 23% z-1.0 | 1556 20% z-5.0 | 52 21% z-1.0 |
| Factory | 22% | 31% | 0.82 | (4) | 880 36% z+7.6 | 866 26% z-0.6 |
| Office | 18% | 25% | 0.91 | (0) | 304 23% z-0.9 | 1163 26% z-0.7 |
| Guild Hall | 16% | 55% | 0.78 | (0) | 795 58% z+21.5 | 454 50% z+10.9 |
| Fortress | 13% | 49% | 0.82 | (0) | 544 53% z+14.9 | 514 45% z+9.3 |
| Harbor | 10% | 27% | 0.84 | (0) | 362 29% z+1.8 | 477 26% z-0.4 |
| Wharf | 9% | 31% | 0.84 | (0) | 356 32% z+3.2 | 390 30% z+1.5 |
| City Hall | 4% | 49% | 0.89 | (0) | 100 43% z+4.1 | 255 52% z+8.9 |
| Residence | 4% | 38% | 0.87 | (0) | 131 38% z+3.5 | 217 38% z+3.6 |
| Customs House | 4% | 39% | 0.90 | (0) | 83 39% z+2.8 | 213 40% z+4.2 |
| Large Warehouse | 4% | 29% | 0.82 | (0) | 156 33% z+2.3 | 138 24% z-0.8 |
| University | 1% | 28% | 0.98 | (0) | (4) | 92 27% z+0.0 |

Some buildings are scarce: 1 copy of each large building, 2–4 of the others. A popular building (Coffee
Roaster, Guild Hall) is often gone before the moment the table recommends.

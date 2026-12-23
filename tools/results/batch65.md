# Self-play results: 80 games, 4 players

- average length: 15.4 rounds, 734 s per game
- game ended by: end of workers 65, end of export points 12, end of building spaces 3
- average winning score: 41.2
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 160 | 11.8 | 33.6 |
| v59 | 160 | 38.2 | 37.9 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 20.8 | 34.6 |
| 1 | 21.7 | 35.8 |
| 2 | 26.0 | 36.1 |
| 3 | 31.5 | 36.5 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 41.28 | 33.59 |
| VP from shipping | 20.84 | 19.07 |
| VP from buildings | 15.61 | 12.96 |
| large building bonus VP | 4.83 | 1.56 |
| doubloons left | 2.34 | 2.18 |
| buildings | 7.74 | 6.98 |
| large buildings | 0.82 | 0.30 |
| plantations | 9.06 | 9.11 |
| quarries | 0.54 | 0.44 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 86 | 41.7 | 36.9 |
| balanced | 101 | 20.3 | 34.0 |
| shipper (>60% shipping) | 133 | 17.8 | 36.3 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 209 | 14.0 |
| 1 | 82 | 42.5 |
| 2 | 27 | 51.9 |
| 3+ | 2 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.84 / 0.97 | 0.93 / 0.94 | 0.72 / 0.82 | 2.49 / 2.74 |
| CAPTAIN | 0.55 / 0.60 | 1.01 / 1.02 | 1.06 / 0.95 | 2.62 / 2.57 |
| CRAFTSMAN | 0.75 / 0.72 | 0.84 / 0.90 | 0.42 / 0.45 | 2.01 / 2.06 |
| MAYOR | 0.94 / 0.83 | 1.04 / 0.85 | 0.78 / 0.59 | 2.76 / 2.27 |
| PROSPECTOR | 0.65 / 0.75 | 0.61 / 0.77 | 0.40 / 0.30 | 1.66 / 1.83 |
| SETTLER | 0.75 / 0.65 | 0.56 / 0.74 | 0.38 / 0.51 | 1.70 / 1.89 |
| TRADER | 0.51 / 0.48 | 1.00 / 0.78 | 0.76 / 0.70 | 2.27 / 1.97 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| TRADER | 7 | 42.9 |
| SETTLER | 59 | 36.2 |
| MAYOR | 70 | 27.9 |
| CRAFTSMAN | 52 | 23.4 |
| CAPTAIN | 15 | 22.2 |
| BUILDER | 62 | 18.8 |
| PROSPECTOR | 55 | 16.4 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CITY_HALL | 16 | 56.2 | 23.4 | 14.3 |
| GUILD_HALL | 51 | 52.0 | 19.9 | 11.8 |
| FORTRESS | 49 | 47.6 | 20.9 | 12.9 |
| UNIVERSITY | 2 | 50.0 | 24.8 | 15.0 |
| SMALL_INDIGO_PLANT | 320 | 25.0 | 0.0 | 2.6 |
| CUSTOMS_HOUSE | 10 | 40.0 | 24.5 | 13.9 |
| COFFEE_ROASTER | 156 | 32.7 | 17.7 | 9.8 |
| RESIDENCE | 16 | 37.5 | 24.3 | 13.9 |
| SMALL_SUGAR_MILL | 160 | 28.8 | 21.2 | 3.8 |
| SMALL_MARKET | 160 | 27.8 | 22.2 | 1.2 |
| HOSPICE | 141 | 27.8 | 22.8 | 11.1 |
| HARBOR | 35 | 29.0 | 24.5 | 13.3 |
| SMALL_WAREHOUSE | 145 | 26.4 | 23.8 | 8.3 |
| TOBACCO_STORAGE | 236 | 25.6 | 23.4 | 8.4 |
| LARGE_MARKET | 85 | 25.5 | 24.8 | 4.1 |
| WHARF | 25 | 23.3 | 25.1 | 13.4 |
| CONSTRUCTION_HUT | 83 | 23.5 | 25.5 | 6.5 |
| FACTORY | 67 | 22.9 | 25.6 | 13.6 |
| HACIENDA | 158 | 23.3 | 26.6 | 5.6 |
| OFFICE | 57 | 21.9 | 25.7 | 14.5 |
| LARGE_WAREHOUSE | 10 | 20.0 | 25.2 | 11.5 |
| LARGE_INDIGO_PLANT | 160 | 21.2 | 28.8 | 6.2 |
| LARGE_SUGAR_MILL | 160 | 19.0 | 31.0 | 5.3 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 160 | 27.8 |
| SMALL_INDIGO_PLANT | 115 | 25.2 |
| LARGE_MARKET | 16 | 18.8 |
| LARGE_SUGAR_MILL | 12 | 12.5 |
| SMALL_SUGAR_MILL | 9 | 0.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 78 | 35.0 |
| COFFEE | 57 | 24.6 |
| TOBACCO | 53 | 22.3 |
| CORN | 52 | 21.5 |
| SUGAR | 47 | 12.8 |
| INDIGO | 33 | 29.3 |

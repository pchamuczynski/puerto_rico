# Self-play results: 50 games, 4 players

- average length: 15.4 rounds, 824 s per game
- game ended by: end of workers 39, end of building spaces 6, end of export points 5
- average winning score: 40.2
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v16 | 50 | 19.7 | 34.7 |
| v21 | 50 | 29.7 | 35.5 |
| v23 | 50 | 34.0 | 35.1 |
| v24 | 50 | 16.7 | 34.6 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 21.7 | 35.1 |
| 1 | 30.7 | 35.6 |
| 2 | 24.0 | 35.0 |
| 3 | 23.7 | 34.2 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.93 | 33.08 |
| VP from shipping | 19.82 | 18.74 |
| VP from buildings | 16.00 | 12.98 |
| large building bonus VP | 4.11 | 1.36 |
| doubloons left | 3.02 | 2.51 |
| buildings | 7.89 | 7.12 |
| large buildings | 0.80 | 0.28 |
| plantations | 8.44 | 8.70 |
| quarries | 0.69 | 0.41 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 49 | 38.1 | 36.6 |
| balanced | 64 | 24.0 | 32.8 |
| shipper (>60% shipping) | 87 | 18.4 | 35.7 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 131 | 17.0 |
| 1 | 55 | 30.3 |
| 2 | 12 | 75.0 |
| 3+ | 2 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.76 / 0.94 | 1.05 / 0.93 | 0.64 / 0.77 | 2.45 / 2.64 |
| CAPTAIN | 0.71 / 0.60 | 0.82 / 1.04 | 0.91 / 0.90 | 2.44 / 2.54 |
| CRAFTSMAN | 0.67 / 0.89 | 0.71 / 0.86 | 0.45 / 0.52 | 1.84 / 2.26 |
| MAYOR | 0.69 / 0.81 | 1.04 / 0.87 | 0.64 / 0.66 | 2.36 / 2.34 |
| PROSPECTOR | 0.73 / 0.70 | 0.82 / 0.77 | 0.58 / 0.46 | 2.13 / 1.93 |
| SETTLER | 0.93 / 0.56 | 0.56 / 0.68 | 0.29 / 0.52 | 1.78 / 1.75 |
| TRADER | 0.51 / 0.50 | 1.00 / 0.86 | 0.85 / 0.62 | 2.36 / 1.98 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 36 | 42.6 |
| CAPTAIN | 16 | 39.6 |
| MAYOR | 29 | 24.1 |
| BUILDER | 49 | 22.1 |
| PROSPECTOR | 37 | 21.6 |
| CRAFTSMAN | 31 | 8.1 |
| TRADER | 2 | 0.0 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| RESIDENCE | 8 | 75.0 | 22.9 | 13.1 |
| CITY_HALL | 12 | 62.5 | 22.6 | 13.8 |
| GUILD_HALL | 30 | 52.8 | 20.1 | 12.2 |
| FACTORY | 38 | 46.9 | 19.9 | 13.2 |
| CUSTOMS_HOUSE | 7 | 42.9 | 24.4 | 15.3 |
| HARBOR | 20 | 40.0 | 23.3 | 13.9 |
| COFFEE_ROASTER | 109 | 28.6 | 20.7 | 9.2 |
| WHARF | 24 | 31.2 | 24.1 | 13.0 |
| FORTRESS | 28 | 29.8 | 24.2 | 12.5 |
| HACIENDA | 97 | 27.7 | 22.5 | 6.9 |
| SMALL_MARKET | 100 | 27.2 | 22.8 | 1.0 |
| LARGE_SUGAR_MILL | 98 | 26.9 | 23.2 | 7.3 |
| CONSTRUCTION_HUT | 81 | 27.2 | 23.5 | 9.8 |
| LARGE_MARKET | 52 | 25.0 | 25.0 | 7.9 |
| LARGE_INDIGO_PLANT | 100 | 24.8 | 25.2 | 1.1 |
| TOBACCO_STORAGE | 140 | 24.6 | 25.8 | 8.0 |
| SMALL_WAREHOUSE | 97 | 24.1 | 25.9 | 8.0 |
| OFFICE | 34 | 20.6 | 25.9 | 14.8 |
| SMALL_SUGAR_MILL | 100 | 21.3 | 28.7 | 4.4 |
| SMALL_INDIGO_PLANT | 199 | 25.0 | 33.3 | 3.7 |
| HOSPICE | 89 | 17.6 | 30.9 | 11.0 |
| UNIVERSITY | 1 | 0.0 | 25.1 | 18.0 |
| LARGE_WAREHOUSE | 3 | 0.0 | 25.4 | 13.0 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 100 | 27.2 |
| LARGE_INDIGO_PLANT | 95 | 24.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 49 | 42.5 |
| COFFEE | 43 | 11.2 |
| INDIGO | 38 | 21.1 |
| CORN | 36 | 33.3 |
| TOBACCO | 28 | 11.9 |
| SUGAR | 6 | 16.7 |

# Self-play results: 50 games, 4 players

- average length: 15.7 rounds, 682 s per game
- game ended by: end of workers 30, end of export points 16, end of building spaces 4
- average winning score: 41.8
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v1 | 100 | 21.5 | 35.2 |
| v15 | 100 | 28.5 | 36.6 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 20.0 | 35.1 |
| 1 | 10.0 | 33.5 |
| 2 | 33.0 | 37.1 |
| 3 | 37.0 | 37.9 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 40.46 | 34.10 |
| VP from shipping | 21.91 | 21.45 |
| VP from buildings | 14.84 | 11.83 |
| large building bonus VP | 3.70 | 0.82 |
| doubloons left | 3.28 | 2.65 |
| buildings | 7.44 | 6.76 |
| large buildings | 0.68 | 0.17 |
| plantations | 9.40 | 9.57 |
| quarries | 0.14 | 0.20 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 23 | 50.0 | 36.4 |
| balanced | 60 | 37.5 | 37.2 |
| shipper (>60% shipping) | 117 | 13.7 | 35.1 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 147 | 12.9 |
| 1 | 43 | 55.8 |
| 2 | 10 | 70.0 |
| 3+ | 0 | 0.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.93 / 0.94 | 0.82 / 0.90 | 0.67 / 0.71 | 2.42 / 2.54 |
| CAPTAIN | 0.61 / 0.62 | 1.11 / 0.95 | 0.79 / 0.98 | 2.51 / 2.55 |
| CRAFTSMAN | 0.81 / 0.79 | 0.70 / 1.00 | 0.65 / 0.65 | 2.16 / 2.44 |
| MAYOR | 0.74 / 0.73 | 0.88 / 0.90 | 0.46 / 0.71 | 2.07 / 2.34 |
| PROSPECTOR | 0.75 / 0.69 | 0.88 / 0.78 | 0.56 / 0.57 | 2.19 / 2.04 |
| SETTLER | 0.56 / 0.76 | 0.65 / 0.76 | 0.44 / 0.50 | 1.65 / 2.02 |
| TRADER | 0.60 / 0.48 | 0.96 / 0.72 | 0.89 / 0.62 | 2.46 / 1.82 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| CRAFTSMAN | 32 | 39.1 |
| PROSPECTOR | 41 | 30.5 |
| SETTLER | 27 | 27.8 |
| TRADER | 8 | 25.0 |
| BUILDER | 38 | 17.1 |
| MAYOR | 42 | 16.7 |
| CAPTAIN | 12 | 16.7 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| GUILD_HALL | 30 | 75.0 | 16.2 | 12.1 |
| RESIDENCE | 6 | 66.7 | 23.7 | 15.5 |
| CITY_HALL | 3 | 66.7 | 24.4 | 16.7 |
| LARGE_WAREHOUSE | 6 | 50.0 | 24.2 | 15.7 |
| FORTRESS | 20 | 47.5 | 22.5 | 13.5 |
| WHARF | 11 | 40.9 | 24.1 | 13.4 |
| FACTORY | 28 | 39.3 | 22.7 | 14.2 |
| TOBACCO_STORAGE | 141 | 29.8 | 13.6 | 8.2 |
| COFFEE_ROASTER | 121 | 31.4 | 15.2 | 10.6 |
| SMALL_MARKET | 100 | 32.0 | 18.0 | 1.8 |
| LARGE_MARKET | 32 | 32.8 | 23.5 | 11.9 |
| SMALL_WAREHOUSE | 92 | 27.2 | 23.1 | 8.6 |
| OFFICE | 11 | 22.7 | 25.1 | 14.8 |
| SMALL_SUGAR_MILL | 99 | 23.2 | 26.7 | 3.6 |
| HACIENDA | 97 | 22.2 | 27.7 | 6.1 |
| LARGE_SUGAR_MILL | 100 | 22.0 | 28.0 | 5.3 |
| HARBOR | 11 | 18.2 | 25.4 | 14.5 |
| CONSTRUCTION_HUT | 95 | 21.1 | 28.6 | 9.6 |
| HOSPICE | 84 | 20.2 | 28.4 | 11.5 |
| LARGE_INDIGO_PLANT | 100 | 16.5 | 33.5 | 1.4 |
| UNIVERSITY | 1 | 0.0 | 25.1 | 18.0 |
| CUSTOMS_HOUSE | 4 | 0.0 | 25.5 | 16.5 |
| SMALL_INDIGO_PLANT | 198 | 24.5 | 75.0 | 3.8 |

## First building bought

| building | player-games | win % |
|---|---|---|
| LARGE_INDIGO_PLANT | 92 | 15.2 |
| SMALL_MARKET | 46 | 40.2 |
| LARGE_SUGAR_MILL | 28 | 30.4 |
| SMALL_INDIGO_PLANT | 24 | 22.9 |
| TOBACCO_STORAGE | 6 | 16.7 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| SUGAR | 43 | 30.2 |
| CORN | 43 | 26.7 |
| INDIGO | 39 | 3.8 |
| COFFEE | 34 | 26.5 |
| TOBACCO | 30 | 36.7 |
| QUARRY | 11 | 36.4 |

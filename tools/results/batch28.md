# Self-play results: 50 games, 4 players

- average length: 15.8 rounds, 864 s per game
- game ended by: end of workers 41, end of export points 6, end of building spaces 3
- average winning score: 39.2
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v16 | 50 | 24.0 | 34.8 |
| v21 | 50 | 27.0 | 35.0 |
| v25 | 50 | 30.0 | 35.9 |
| v26 | 50 | 19.0 | 33.0 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 22.0 | 34.4 |
| 1 | 18.0 | 34.3 |
| 2 | 24.0 | 35.0 |
| 3 | 36.0 | 35.2 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.25 | 32.80 |
| VP from shipping | 21.47 | 18.80 |
| VP from buildings | 14.22 | 12.72 |
| large building bonus VP | 3.56 | 1.28 |
| doubloons left | 2.32 | 2.65 |
| buildings | 7.31 | 7.06 |
| large buildings | 0.61 | 0.28 |
| plantations | 9.14 | 9.05 |
| quarries | 0.47 | 0.44 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 44 | 28.4 | 35.8 |
| balanced | 64 | 26.6 | 33.2 |
| shipper (>60% shipping) | 92 | 22.3 | 35.2 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 138 | 18.5 |
| 1 | 50 | 37.0 |
| 2 | 11 | 54.5 |
| 3+ | 1 | 0.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.80 / 1.01 | 0.95 / 0.95 | 0.88 / 0.71 | 2.63 / 2.67 |
| CAPTAIN | 0.83 / 0.57 | 1.03 / 0.98 | 0.81 / 1.07 | 2.68 / 2.62 |
| CRAFTSMAN | 0.75 / 0.76 | 0.88 / 0.79 | 0.69 / 0.52 | 2.32 / 2.08 |
| MAYOR | 0.76 / 0.79 | 0.93 / 0.84 | 0.64 / 0.65 | 2.34 / 2.28 |
| PROSPECTOR | 0.90 / 0.64 | 0.83 / 0.75 | 0.69 / 0.50 | 2.42 / 1.89 |
| SETTLER | 0.58 / 0.68 | 0.66 / 0.74 | 0.34 / 0.60 | 1.58 / 2.02 |
| TRADER | 0.39 / 0.56 | 0.71 / 0.94 | 0.78 / 0.72 | 1.88 / 2.23 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| PROSPECTOR | 39 | 30.8 |
| MAYOR | 36 | 27.8 |
| SETTLER | 31 | 27.4 |
| CAPTAIN | 19 | 26.3 |
| CRAFTSMAN | 28 | 23.2 |
| BUILDER | 43 | 18.6 |
| TRADER | 4 | 0.0 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| GUILD_HALL | 29 | 50.0 | 20.8 | 13.0 |
| FORTRESS | 16 | 50.0 | 22.8 | 13.8 |
| UNIVERSITY | 2 | 50.0 | 24.7 | 15.5 |
| SMALL_INDIGO_PLANT | 200 | 25.0 | 0.0 | 3.0 |
| TOBACCO_STORAGE | 141 | 29.1 | 15.3 | 8.6 |
| SMALL_WAREHOUSE | 95 | 30.5 | 20.0 | 7.5 |
| WHARF | 13 | 34.6 | 24.3 | 14.5 |
| CITY_HALL | 8 | 31.2 | 24.7 | 14.8 |
| RESIDENCE | 13 | 30.8 | 24.6 | 13.8 |
| COFFEE_ROASTER | 105 | 27.6 | 22.1 | 10.7 |
| LARGE_MARKET | 64 | 28.1 | 23.5 | 6.5 |
| HARBOR | 9 | 27.8 | 24.9 | 13.9 |
| OFFICE | 20 | 27.5 | 24.7 | 15.6 |
| SMALL_SUGAR_MILL | 100 | 26.0 | 24.0 | 4.0 |
| HOSPICE | 86 | 25.0 | 25.0 | 11.3 |
| CONSTRUCTION_HUT | 86 | 23.3 | 26.3 | 9.2 |
| FACTORY | 33 | 21.2 | 25.7 | 13.8 |
| LARGE_SUGAR_MILL | 100 | 22.5 | 27.5 | 6.8 |
| HACIENDA | 93 | 22.0 | 27.6 | 6.0 |
| LARGE_INDIGO_PLANT | 100 | 22.0 | 28.0 | 3.7 |
| CUSTOMS_HOUSE | 9 | 16.7 | 25.4 | 16.2 |
| SMALL_MARKET | 100 | 19.0 | 31.0 | 1.2 |
| LARGE_WAREHOUSE | 5 | 0.0 | 25.6 | 12.8 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 99 | 19.2 |
| SMALL_INDIGO_PLANT | 50 | 34.0 |
| LARGE_INDIGO_PLANT | 32 | 28.1 |
| LARGE_SUGAR_MILL | 11 | 27.3 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 46 | 21.7 |
| QUARRY | 45 | 22.2 |
| INDIGO | 37 | 29.7 |
| TOBACCO | 26 | 23.1 |
| COFFEE | 25 | 22.0 |
| SUGAR | 21 | 35.7 |

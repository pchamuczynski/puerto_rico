# Self-play results: 50 games, 4 players

- average length: 15.6 rounds, 643 s per game
- game ended by: end of workers 34, end of export points 15, end of building spaces 1
- average winning score: 41.0
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v1 | 100 | 24.0 | 35.5 |
| v3 | 100 | 26.0 | 36.3 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 29.0 | 34.8 |
| 1 | 24.0 | 36.1 |
| 2 | 27.0 | 36.5 |
| 3 | 20.0 | 36.3 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.97 | 34.25 |
| VP from shipping | 21.81 | 20.88 |
| VP from buildings | 14.66 | 12.11 |
| large building bonus VP | 3.49 | 1.26 |
| doubloons left | 3.22 | 2.28 |
| buildings | 7.46 | 6.88 |
| large buildings | 0.64 | 0.26 |
| plantations | 9.24 | 9.45 |
| quarries | 0.22 | 0.15 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 27 | 40.7 | 37.4 |
| balanced | 68 | 32.4 | 36.3 |
| shipper (>60% shipping) | 105 | 16.2 | 35.4 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 136 | 15.8 |
| 1 | 53 | 38.7 |
| 2 | 11 | 72.7 |
| 3+ | 0 | 0.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.83 / 0.97 | 0.95 / 0.85 | 0.59 / 0.74 | 2.37 / 2.57 |
| CAPTAIN | 0.54 / 0.64 | 0.95 / 1.06 | 0.98 / 0.89 | 2.47 / 2.58 |
| CRAFTSMAN | 1.05 / 0.74 | 0.83 / 0.89 | 0.56 / 0.68 | 2.44 / 2.32 |
| MAYOR | 0.64 / 0.84 | 0.92 / 0.82 | 0.76 / 0.59 | 2.32 / 2.24 |
| PROSPECTOR | 0.58 / 0.76 | 0.90 / 0.84 | 0.49 / 0.55 | 1.97 / 2.15 |
| SETTLER | 0.83 / 0.60 | 0.63 / 0.74 | 0.49 / 0.47 | 1.95 / 1.82 |
| TRADER | 0.53 / 0.45 | 0.83 / 0.80 | 0.73 / 0.70 | 2.08 / 1.95 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| TRADER | 5 | 60.0 |
| SETTLER | 26 | 50.0 |
| MAYOR | 47 | 24.5 |
| BUILDER | 33 | 24.2 |
| CRAFTSMAN | 39 | 16.7 |
| CAPTAIN | 9 | 16.7 |
| PROSPECTOR | 41 | 15.9 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| GUILD_HALL | 32 | 57.8 | 18.8 | 12.8 |
| HARBOR | 7 | 57.1 | 23.8 | 14.6 |
| WHARF | 11 | 50.0 | 23.5 | 13.8 |
| RESIDENCE | 8 | 50.0 | 24.0 | 14.0 |
| CUSTOMS_HOUSE | 8 | 50.0 | 24.0 | 15.0 |
| CITY_HALL | 5 | 50.0 | 24.4 | 16.4 |
| SMALL_INDIGO_PLANT | 200 | 25.0 | 0.0 | 4.1 |
| TOBACCO_STORAGE | 141 | 31.6 | 9.3 | 8.2 |
| OFFICE | 12 | 37.5 | 24.2 | 16.2 |
| FORTRESS | 22 | 34.1 | 23.9 | 13.6 |
| UNIVERSITY | 3 | 33.3 | 24.9 | 16.7 |
| COFFEE_ROASTER | 104 | 28.4 | 21.4 | 10.6 |
| SMALL_MARKET | 100 | 28.5 | 21.5 | 2.3 |
| LARGE_WAREHOUSE | 5 | 30.0 | 24.9 | 11.6 |
| LARGE_MARKET | 50 | 28.0 | 24.0 | 12.5 |
| FACTORY | 23 | 28.3 | 24.6 | 13.8 |
| LARGE_SUGAR_MILL | 100 | 26.0 | 24.0 | 3.9 |
| SMALL_SUGAR_MILL | 100 | 24.5 | 25.5 | 4.2 |
| HACIENDA | 96 | 24.0 | 26.0 | 6.6 |
| LARGE_INDIGO_PLANT | 100 | 23.0 | 27.0 | 1.4 |
| SMALL_WAREHOUSE | 95 | 22.6 | 27.1 | 9.1 |
| CONSTRUCTION_HUT | 95 | 17.9 | 31.4 | 9.1 |
| HOSPICE | 93 | 15.6 | 33.2 | 10.9 |

## First building bought

| building | player-games | win % |
|---|---|---|
| LARGE_INDIGO_PLANT | 99 | 23.2 |
| SMALL_INDIGO_PLANT | 35 | 30.0 |
| LARGE_SUGAR_MILL | 33 | 19.7 |
| SMALL_MARKET | 23 | 30.4 |
| TOBACCO_STORAGE | 5 | 40.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| SUGAR | 44 | 33.0 |
| COFFEE | 41 | 13.4 |
| CORN | 39 | 24.4 |
| INDIGO | 37 | 20.3 |
| TOBACCO | 26 | 25.0 |
| QUARRY | 13 | 50.0 |

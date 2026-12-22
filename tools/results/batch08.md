# Self-play results: 50 games, 4 players

- average length: 15.8 rounds, 776 s per game
- game ended by: end of workers 45, end of export points 4, end of building spaces 1
- average winning score: 40.3
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v1 | 100 | 22.0 | 34.7 |
| v8 | 100 | 28.0 | 35.2 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 15.0 | 34.3 |
| 1 | 18.0 | 33.6 |
| 2 | 31.0 | 35.5 |
| 3 | 36.0 | 36.4 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 40.72 | 32.88 |
| VP from shipping | 20.08 | 19.24 |
| VP from buildings | 16.15 | 12.43 |
| large building bonus VP | 4.49 | 1.22 |
| doubloons left | 3.36 | 3.24 |
| buildings | 7.77 | 6.84 |
| large buildings | 0.83 | 0.24 |
| plantations | 8.58 | 9.07 |
| quarries | 0.28 | 0.13 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 42 | 35.7 | 36.8 |
| balanced | 71 | 30.3 | 35.4 |
| shipper (>60% shipping) | 87 | 15.5 | 33.7 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 138 | 15.6 |
| 1 | 45 | 42.2 |
| 2 | 16 | 53.1 |
| 3+ | 1 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.92 / 0.84 | 1.04 / 0.90 | 0.66 / 0.73 | 2.62 / 2.47 |
| CAPTAIN | 0.72 / 0.59 | 0.92 / 1.01 | 0.91 / 0.89 | 2.55 / 2.48 |
| CRAFTSMAN | 0.68 / 0.84 | 0.75 / 0.87 | 0.64 / 0.56 | 2.08 / 2.28 |
| MAYOR | 0.96 / 0.73 | 0.89 / 0.93 | 0.77 / 0.73 | 2.62 / 2.39 |
| PROSPECTOR | 0.64 / 0.82 | 0.75 / 0.80 | 0.57 / 0.67 | 1.96 / 2.29 |
| SETTLER | 0.58 / 0.71 | 0.55 / 0.68 | 0.40 / 0.53 | 1.53 / 1.93 |
| TRADER | 0.49 / 0.46 | 1.09 / 0.81 | 0.91 / 0.70 | 2.49 / 1.97 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| TRADER | 5 | 40.0 |
| MAYOR | 44 | 31.8 |
| PROSPECTOR | 42 | 26.2 |
| CRAFTSMAN | 33 | 22.7 |
| CAPTAIN | 11 | 22.7 |
| SETTLER | 37 | 21.6 |
| BUILDER | 28 | 17.9 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| UNIVERSITY | 1 | 100.0 | 24.6 | 16.0 |
| LARGE_WAREHOUSE | 6 | 66.7 | 23.7 | 13.2 |
| GUILD_HALL | 29 | 56.9 | 19.6 | 12.9 |
| RESIDENCE | 12 | 50.0 | 23.4 | 14.5 |
| COFFEE_ROASTER | 124 | 33.1 | 11.8 | 9.3 |
| FORTRESS | 20 | 42.5 | 23.1 | 13.2 |
| CITY_HALL | 7 | 42.9 | 24.4 | 14.6 |
| CUSTOMS_HOUSE | 12 | 41.7 | 23.9 | 15.2 |
| TOBACCO_STORAGE | 145 | 29.0 | 14.5 | 7.6 |
| SMALL_MARKET | 100 | 32.0 | 18.0 | 2.2 |
| FACTORY | 28 | 35.7 | 23.3 | 12.8 |
| LARGE_MARKET | 76 | 32.2 | 20.6 | 11.8 |
| WHARF | 12 | 29.2 | 24.7 | 13.8 |
| OFFICE | 23 | 26.1 | 24.9 | 14.6 |
| SMALL_WAREHOUSE | 84 | 25.0 | 25.0 | 9.0 |
| LARGE_SUGAR_MILL | 100 | 25.0 | 25.0 | 4.7 |
| HOSPICE | 84 | 24.4 | 25.4 | 11.0 |
| SMALL_SUGAR_MILL | 100 | 23.0 | 27.0 | 5.1 |
| SMALL_INDIGO_PLANT | 195 | 24.9 | 30.0 | 4.5 |
| HACIENDA | 83 | 19.3 | 29.1 | 8.0 |
| CONSTRUCTION_HUT | 69 | 17.4 | 29.0 | 10.9 |
| LARGE_INDIGO_PLANT | 100 | 19.0 | 31.0 | 1.7 |
| HARBOR | 8 | 12.5 | 25.5 | 13.6 |

## First building bought

| building | player-games | win % |
|---|---|---|
| LARGE_INDIGO_PLANT | 93 | 18.8 |
| SMALL_MARKET | 45 | 36.7 |
| LARGE_SUGAR_MILL | 34 | 33.8 |
| SMALL_INDIGO_PLANT | 13 | 0.0 |
| TOBACCO_STORAGE | 10 | 30.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 45 | 21.1 |
| COFFEE | 40 | 22.5 |
| TOBACCO | 40 | 30.0 |
| SUGAR | 36 | 26.4 |
| INDIGO | 29 | 20.7 |
| QUARRY | 10 | 40.0 |

# Self-play results: 50 games, 4 players

- average length: 15.4 rounds, 781 s per game
- game ended by: end of workers 38, end of export points 11, end of building spaces 1
- average winning score: 40.1
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v1 | 100 | 19.7 | 34.6 |
| v15 | 100 | 30.3 | 35.6 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 15.7 | 33.6 |
| 1 | 20.7 | 34.7 |
| 2 | 33.7 | 36.1 |
| 3 | 30.0 | 36.1 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.75 | 33.29 |
| VP from shipping | 21.47 | 20.20 |
| VP from buildings | 14.07 | 12.35 |
| large building bonus VP | 4.21 | 0.74 |
| doubloons left | 2.32 | 3.01 |
| buildings | 7.23 | 6.83 |
| large buildings | 0.74 | 0.20 |
| plantations | 9.37 | 9.50 |
| quarries | 0.25 | 0.19 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 36 | 48.6 | 38.2 |
| balanced | 61 | 23.5 | 33.7 |
| shipper (>60% shipping) | 103 | 17.6 | 34.9 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 141 | 13.5 |
| 1 | 49 | 49.0 |
| 2 | 9 | 66.7 |
| 3+ | 1 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.89 / 0.93 | 1.09 / 0.83 | 0.79 / 0.62 | 2.77 / 2.37 |
| CAPTAIN | 0.75 / 0.58 | 1.11 / 1.06 | 0.93 / 0.82 | 2.79 / 2.45 |
| CRAFTSMAN | 0.89 / 0.73 | 0.79 / 0.92 | 0.49 / 0.64 | 2.18 / 2.29 |
| MAYOR | 0.86 / 0.79 | 0.86 / 0.78 | 0.60 / 0.63 | 2.32 / 2.20 |
| PROSPECTOR | 0.51 / 0.74 | 0.75 / 0.77 | 0.44 / 0.62 | 1.70 / 2.13 |
| SETTLER | 0.68 / 0.73 | 0.58 / 0.84 | 0.42 / 0.45 | 1.68 / 2.02 |
| TRADER | 0.40 / 0.50 | 0.82 / 0.80 | 0.77 / 0.67 | 2.00 / 1.98 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| CRAFTSMAN | 32 | 37.0 |
| CAPTAIN | 15 | 36.7 |
| SETTLER | 33 | 27.3 |
| MAYOR | 41 | 26.4 |
| BUILDER | 36 | 22.2 |
| PROSPECTOR | 34 | 14.2 |
| TRADER | 9 | 0.0 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CUSTOMS_HOUSE | 8 | 75.0 | 22.9 | 14.9 |
| GUILD_HALL | 29 | 62.1 | 18.7 | 12.5 |
| CITY_HALL | 6 | 58.3 | 24.0 | 15.7 |
| RESIDENCE | 6 | 50.0 | 24.2 | 13.7 |
| FORTRESS | 22 | 43.2 | 22.8 | 13.8 |
| SMALL_WAREHOUSE | 84 | 31.9 | 20.0 | 8.9 |
| TOBACCO_STORAGE | 145 | 27.9 | 17.3 | 8.0 |
| SMALL_MARKET | 100 | 29.2 | 20.8 | 2.1 |
| OFFICE | 21 | 31.0 | 24.3 | 15.9 |
| COFFEE_ROASTER | 119 | 25.8 | 23.9 | 10.5 |
| LARGE_MARKET | 30 | 25.0 | 25.0 | 11.4 |
| SMALL_SUGAR_MILL | 99 | 24.4 | 25.6 | 4.2 |
| HOSPICE | 89 | 22.8 | 26.7 | 10.8 |
| LARGE_SUGAR_MILL | 99 | 22.1 | 27.9 | 4.5 |
| WHARF | 12 | 19.4 | 25.4 | 14.0 |
| HACIENDA | 96 | 21.7 | 28.0 | 7.0 |
| LARGE_INDIGO_PLANT | 100 | 21.7 | 28.3 | 1.4 |
| CONSTRUCTION_HUT | 85 | 20.2 | 28.6 | 9.2 |
| LARGE_WAREHOUSE | 6 | 16.7 | 25.3 | 13.7 |
| HARBOR | 6 | 16.7 | 25.3 | 14.7 |
| FACTORY | 29 | 13.2 | 27.0 | 13.7 |
| SMALL_INDIGO_PLANT | 197 | 24.4 | 66.7 | 3.9 |

## First building bought

| building | player-games | win % |
|---|---|---|
| LARGE_INDIGO_PLANT | 92 | 18.7 |
| SMALL_MARKET | 42 | 41.3 |
| LARGE_SUGAR_MILL | 29 | 19.0 |
| SMALL_INDIGO_PLANT | 21 | 11.9 |
| TOBACCO_STORAGE | 8 | 43.8 |
| SMALL_SUGAR_MILL | 8 | 50.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| SUGAR | 45 | 30.7 |
| TOBACCO | 41 | 31.7 |
| INDIGO | 38 | 17.5 |
| CORN | 34 | 19.1 |
| COFFEE | 29 | 17.2 |
| QUARRY | 13 | 38.5 |

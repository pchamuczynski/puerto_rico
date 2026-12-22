# Self-play results: 50 games, 4 players

- average length: 15.6 rounds, 734 s per game
- game ended by: end of workers 40, end of export points 9, end of building spaces 1
- average winning score: 40.1
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v15 | 50 | 30.0 | 35.1 |
| v16 | 50 | 38.0 | 35.4 |
| v17 | 50 | 14.0 | 34.5 |
| v18 | 50 | 18.0 | 34.6 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 21.0 | 33.7 |
| 1 | 20.0 | 34.8 |
| 2 | 31.0 | 36.2 |
| 3 | 28.0 | 34.9 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.75 | 33.01 |
| VP from shipping | 20.23 | 20.06 |
| VP from buildings | 14.95 | 11.90 |
| large building bonus VP | 4.57 | 1.04 |
| doubloons left | 3.68 | 3.17 |
| buildings | 7.36 | 6.81 |
| large buildings | 0.75 | 0.22 |
| plantations | 8.59 | 9.07 |
| quarries | 0.38 | 0.29 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 35 | 48.6 | 36.4 |
| balanced | 58 | 29.3 | 34.2 |
| shipper (>60% shipping) | 107 | 15.0 | 34.8 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 137 | 13.5 |
| 1 | 54 | 47.2 |
| 2 | 8 | 62.5 |
| 3+ | 1 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.84 / 1.01 | 0.86 / 0.88 | 0.57 / 0.61 | 2.27 / 2.51 |
| CAPTAIN | 0.75 / 0.60 | 0.88 / 1.06 | 0.86 / 0.90 | 2.48 / 2.56 |
| CRAFTSMAN | 0.73 / 0.85 | 0.82 / 0.87 | 0.61 / 0.66 | 2.16 / 2.38 |
| MAYOR | 0.70 / 0.76 | 0.89 / 0.94 | 0.82 / 0.58 | 2.41 / 2.28 |
| PROSPECTOR | 0.73 / 0.81 | 0.89 / 0.81 | 0.70 / 0.58 | 2.32 / 2.20 |
| SETTLER | 0.68 / 0.53 | 0.66 / 0.69 | 0.41 / 0.49 | 1.75 / 1.71 |
| TRADER | 0.57 / 0.42 | 1.00 / 0.76 | 0.68 / 0.74 | 2.25 / 1.92 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 22 | 36.4 |
| CAPTAIN | 17 | 32.4 |
| MAYOR | 33 | 27.3 |
| CRAFTSMAN | 28 | 26.8 |
| BUILDER | 44 | 21.6 |
| PROSPECTOR | 48 | 19.8 |
| TRADER | 8 | 12.5 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| WHARF | 5 | 90.0 | 23.3 | 14.0 |
| GUILD_HALL | 29 | 65.5 | 18.1 | 12.9 |
| CUSTOMS_HOUSE | 6 | 66.7 | 23.7 | 14.8 |
| FACTORY | 24 | 58.3 | 20.5 | 14.1 |
| FORTRESS | 24 | 43.8 | 22.4 | 13.4 |
| RESIDENCE | 8 | 37.5 | 24.5 | 14.9 |
| TOBACCO_STORAGE | 138 | 28.3 | 17.7 | 8.8 |
| HARBOR | 13 | 34.6 | 24.3 | 13.7 |
| CITY_HALL | 6 | 33.3 | 24.7 | 14.2 |
| COFFEE_ROASTER | 120 | 28.3 | 20.0 | 10.7 |
| SMALL_WAREHOUSE | 96 | 26.0 | 24.0 | 8.2 |
| LARGE_SUGAR_MILL | 100 | 26.0 | 24.0 | 5.5 |
| SMALL_MARKET | 100 | 25.5 | 24.5 | 1.2 |
| LARGE_MARKET | 38 | 23.7 | 25.3 | 11.5 |
| LARGE_INDIGO_PLANT | 100 | 23.5 | 26.5 | 1.3 |
| SMALL_SUGAR_MILL | 99 | 23.2 | 26.7 | 3.6 |
| HACIENDA | 96 | 20.8 | 28.8 | 6.0 |
| CONSTRUCTION_HUT | 91 | 18.7 | 30.3 | 9.2 |
| OFFICE | 13 | 11.5 | 25.9 | 16.2 |
| HOSPICE | 87 | 16.1 | 31.9 | 10.9 |
| LARGE_WAREHOUSE | 1 | 0.0 | 25.1 | 12.0 |
| SMALL_INDIGO_PLANT | 199 | 24.6 | 100.0 | 3.6 |

## First building bought

| building | player-games | win % |
|---|---|---|
| LARGE_INDIGO_PLANT | 93 | 23.1 |
| SMALL_MARKET | 88 | 27.3 |
| LARGE_SUGAR_MILL | 16 | 28.1 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| INDIGO | 41 | 28.0 |
| CORN | 38 | 17.1 |
| QUARRY | 36 | 36.1 |
| COFFEE | 31 | 25.8 |
| SUGAR | 31 | 24.2 |
| TOBACCO | 23 | 15.2 |

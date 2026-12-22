# Self-play results: 50 games, 4 players

- average length: 15.6 rounds, 760 s per game
- game ended by: end of workers 41, end of building spaces 6, end of export points 3
- average winning score: 40.2
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v16 | 50 | 22.7 | 34.8 |
| v21 | 50 | 27.0 | 35.6 |
| v23 | 50 | 21.7 | 34.3 |
| v25 | 50 | 28.7 | 35.9 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 16.0 | 34.0 |
| 1 | 30.7 | 36.4 |
| 2 | 25.7 | 35.2 |
| 3 | 27.7 | 35.0 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.53 | 33.27 |
| VP from shipping | 19.82 | 19.01 |
| VP from buildings | 15.45 | 12.98 |
| large building bonus VP | 4.27 | 1.29 |
| doubloons left | 2.13 | 2.65 |
| buildings | 7.68 | 7.13 |
| large buildings | 0.73 | 0.29 |
| plantations | 8.82 | 8.99 |
| quarries | 0.47 | 0.47 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 53 | 35.8 | 36.0 |
| balanced | 61 | 27.9 | 35.4 |
| shipper (>60% shipping) | 86 | 16.3 | 34.4 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 129 | 14.7 |
| 1 | 58 | 39.7 |
| 2 | 12 | 58.3 |
| 3+ | 1 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.98 / 0.81 | 0.97 / 0.91 | 0.60 / 0.79 | 2.55 / 2.51 |
| CAPTAIN | 0.58 / 0.66 | 0.98 / 1.06 | 1.23 / 0.79 | 2.80 / 2.51 |
| CRAFTSMAN | 0.75 / 0.76 | 0.65 / 0.94 | 0.47 / 0.62 | 1.87 / 2.32 |
| MAYOR | 0.70 / 0.84 | 1.07 / 0.80 | 0.63 / 0.66 | 2.40 / 2.30 |
| PROSPECTOR | 0.68 / 0.76 | 0.80 / 0.79 | 0.38 / 0.64 | 1.87 / 2.19 |
| SETTLER | 0.75 / 0.65 | 0.60 / 0.64 | 0.65 / 0.44 | 2.00 / 1.74 |
| TRADER | 0.55 / 0.51 | 0.93 / 0.86 | 0.70 / 0.69 | 2.18 / 2.05 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| MAYOR | 30 | 36.7 |
| CRAFTSMAN | 20 | 35.0 |
| CAPTAIN | 20 | 29.2 |
| SETTLER | 35 | 26.7 |
| PROSPECTOR | 45 | 18.5 |
| BUILDER | 47 | 18.1 |
| TRADER | 3 | 0.0 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| RESIDENCE | 10 | 65.0 | 22.9 | 13.0 |
| CITY_HALL | 8 | 62.5 | 23.4 | 14.6 |
| GUILD_HALL | 30 | 48.3 | 20.9 | 12.1 |
| UNIVERSITY | 4 | 50.0 | 24.5 | 15.5 |
| SMALL_INDIGO_PLANT | 200 | 25.0 | 0.0 | 3.4 |
| OFFICE | 20 | 47.5 | 22.5 | 14.8 |
| FORTRESS | 26 | 42.3 | 22.4 | 13.1 |
| HARBOR | 11 | 40.9 | 24.1 | 12.7 |
| TOBACCO_STORAGE | 142 | 29.0 | 15.2 | 7.4 |
| LARGE_WAREHOUSE | 6 | 33.3 | 24.7 | 13.3 |
| FACTORY | 38 | 31.6 | 23.5 | 13.1 |
| LARGE_MARKET | 49 | 29.3 | 23.6 | 7.8 |
| SMALL_WAREHOUSE | 97 | 27.1 | 23.0 | 8.6 |
| LARGE_INDIGO_PLANT | 100 | 26.7 | 23.3 | 2.3 |
| COFFEE_ROASTER | 121 | 26.3 | 23.0 | 9.4 |
| CUSTOMS_HOUSE | 11 | 27.3 | 24.9 | 15.3 |
| HOSPICE | 87 | 25.5 | 24.6 | 11.2 |
| SMALL_SUGAR_MILL | 99 | 24.4 | 25.6 | 4.6 |
| SMALL_MARKET | 100 | 23.3 | 26.7 | 1.1 |
| WHARF | 19 | 21.1 | 25.4 | 13.9 |
| HACIENDA | 97 | 22.3 | 27.5 | 7.1 |
| CONSTRUCTION_HUT | 86 | 19.4 | 29.2 | 9.9 |
| LARGE_SUGAR_MILL | 98 | 19.2 | 30.6 | 6.9 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 97 | 24.1 |
| LARGE_INDIGO_PLANT | 65 | 23.6 |
| SMALL_INDIGO_PLANT | 29 | 28.7 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| INDIGO | 50 | 29.7 |
| QUARRY | 46 | 27.9 |
| CORN | 33 | 28.3 |
| TOBACCO | 31 | 27.4 |
| COFFEE | 29 | 10.3 |
| SUGAR | 11 | 13.6 |

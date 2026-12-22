# Self-play results: 50 games, 4 players

- average length: 15.7 rounds, 680 s per game
- game ended by: end of workers 35, end of export points 14, end of building spaces 1
- average winning score: 40.7
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v1 | 100 | 22.5 | 35.4 |
| v3 | 100 | 27.5 | 36.3 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 24.0 | 35.4 |
| 1 | 16.0 | 34.6 |
| 2 | 31.0 | 36.5 |
| 3 | 29.0 | 36.9 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 40.25 | 34.03 |
| VP from shipping | 22.61 | 20.79 |
| VP from buildings | 14.25 | 12.08 |
| large building bonus VP | 3.39 | 1.16 |
| doubloons left | 2.90 | 2.60 |
| buildings | 7.37 | 6.82 |
| large buildings | 0.61 | 0.22 |
| plantations | 9.32 | 9.54 |
| quarries | 0.25 | 0.13 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 29 | 51.7 | 39.0 |
| balanced | 65 | 21.5 | 34.8 |
| shipper (>60% shipping) | 106 | 19.8 | 35.7 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 145 | 16.2 |
| 1 | 46 | 44.6 |
| 2 | 6 | 50.0 |
| 3+ | 3 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.95 / 0.89 | 0.88 / 0.92 | 0.76 / 0.62 | 2.59 / 2.43 |
| CAPTAIN | 0.54 / 0.62 | 1.19 / 1.02 | 0.97 / 0.91 | 2.69 / 2.56 |
| CRAFTSMAN | 0.71 / 0.88 | 0.73 / 0.93 | 0.54 / 0.71 | 1.98 / 2.52 |
| MAYOR | 0.90 / 0.75 | 0.90 / 0.82 | 0.56 / 0.69 | 2.36 / 2.26 |
| PROSPECTOR | 0.83 / 0.71 | 0.92 / 0.81 | 0.51 / 0.60 | 2.25 / 2.12 |
| SETTLER | 0.76 / 0.65 | 0.63 / 0.67 | 0.51 / 0.55 | 1.90 / 1.87 |
| TRADER | 0.31 / 0.50 | 0.76 / 0.82 | 0.83 / 0.65 | 1.90 / 1.97 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 28 | 33.9 |
| TRADER | 3 | 33.3 |
| CAPTAIN | 12 | 29.2 |
| PROSPECTOR | 37 | 24.3 |
| MAYOR | 45 | 23.3 |
| BUILDER | 30 | 23.3 |
| CRAFTSMAN | 45 | 21.1 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CITY_HALL | 4 | 75.0 | 24.0 | 15.2 |
| GUILD_HALL | 27 | 66.7 | 18.5 | 12.3 |
| FORTRESS | 21 | 50.0 | 22.1 | 13.3 |
| WHARF | 11 | 45.5 | 23.8 | 13.5 |
| RESIDENCE | 7 | 42.9 | 24.4 | 14.3 |
| LARGE_SUGAR_MILL | 100 | 33.0 | 17.0 | 4.6 |
| COFFEE_ROASTER | 111 | 29.7 | 19.1 | 10.6 |
| FACTORY | 23 | 30.4 | 24.3 | 14.5 |
| LARGE_MARKET | 55 | 29.1 | 23.4 | 12.0 |
| LARGE_WAREHOUSE | 5 | 30.0 | 24.9 | 12.4 |
| SMALL_WAREHOUSE | 91 | 26.4 | 23.9 | 9.3 |
| SMALL_MARKET | 100 | 25.5 | 24.5 | 2.5 |
| CONSTRUCTION_HUT | 91 | 25.3 | 24.8 | 9.1 |
| TOBACCO_STORAGE | 145 | 24.8 | 25.5 | 8.2 |
| OFFICE | 7 | 21.4 | 25.1 | 15.4 |
| SMALL_SUGAR_MILL | 100 | 23.0 | 27.0 | 4.2 |
| HOSPICE | 90 | 22.2 | 27.3 | 11.4 |
| HACIENDA | 97 | 22.2 | 27.7 | 6.7 |
| CUSTOMS_HOUSE | 8 | 12.5 | 25.5 | 15.0 |
| HARBOR | 5 | 10.0 | 25.4 | 13.0 |
| LARGE_INDIGO_PLANT | 100 | 17.0 | 33.0 | 1.5 |
| SMALL_INDIGO_PLANT | 198 | 24.7 | 50.0 | 4.2 |

## First building bought

| building | player-games | win % |
|---|---|---|
| LARGE_INDIGO_PLANT | 97 | 16.5 |
| SMALL_INDIGO_PLANT | 29 | 31.0 |
| SMALL_MARKET | 28 | 33.9 |
| LARGE_SUGAR_MILL | 26 | 34.6 |
| TOBACCO_STORAGE | 9 | 27.8 |
| COFFEE_ROASTER | 6 | 33.3 |
| SMALL_SUGAR_MILL | 5 | 40.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 49 | 18.4 |
| SUGAR | 45 | 33.3 |
| TOBACCO | 35 | 22.9 |
| COFFEE | 32 | 21.9 |
| INDIGO | 28 | 14.3 |
| QUARRY | 11 | 63.6 |

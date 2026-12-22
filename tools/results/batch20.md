# Self-play results: 50 games, 4 players

- average length: 15.3 rounds, 704 s per game
- game ended by: end of workers 36, end of export points 14
- average winning score: 39.6
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v1 | 100 | 20.7 | 34.7 |
| v15 | 100 | 29.3 | 35.7 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 27.7 | 35.5 |
| 1 | 14.7 | 34.1 |
| 2 | 37.7 | 35.9 |
| 3 | 20.0 | 35.3 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 38.42 | 33.87 |
| VP from shipping | 21.07 | 21.35 |
| VP from buildings | 14.20 | 11.72 |
| large building bonus VP | 3.15 | 0.79 |
| doubloons left | 3.47 | 3.57 |
| buildings | 7.20 | 6.79 |
| large buildings | 0.54 | 0.16 |
| plantations | 9.22 | 9.29 |
| quarries | 0.27 | 0.13 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 19 | 44.7 | 37.6 |
| balanced | 66 | 38.4 | 35.8 |
| shipper (>60% shipping) | 115 | 14.1 | 34.5 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 149 | 15.4 |
| 1 | 47 | 51.1 |
| 2 | 4 | 75.0 |
| 3+ | 0 | 0.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.88 / 0.97 | 0.85 / 0.95 | 0.63 / 0.57 | 2.36 / 2.49 |
| CAPTAIN | 0.59 / 0.63 | 0.90 / 1.10 | 0.81 / 0.90 | 2.31 / 2.63 |
| CRAFTSMAN | 0.83 / 0.74 | 0.90 / 0.85 | 0.51 / 0.62 | 2.24 / 2.21 |
| MAYOR | 0.80 / 0.80 | 0.95 / 0.80 | 0.47 / 0.62 | 2.22 / 2.22 |
| PROSPECTOR | 0.61 / 0.74 | 0.71 / 0.89 | 0.47 / 0.54 | 1.80 / 2.16 |
| SETTLER | 0.83 / 0.69 | 0.75 / 0.67 | 0.34 / 0.48 | 1.92 / 1.83 |
| TRADER | 0.46 / 0.43 | 0.95 / 0.74 | 0.90 / 0.62 | 2.31 / 1.79 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 35 | 43.8 |
| BUILDER | 33 | 27.3 |
| CAPTAIN | 11 | 22.7 |
| CRAFTSMAN | 35 | 21.0 |
| MAYOR | 45 | 19.6 |
| PROSPECTOR | 37 | 18.9 |
| TRADER | 4 | 0.0 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CUSTOMS_HOUSE | 3 | 66.7 | 24.4 | 12.7 |
| GUILD_HALL | 27 | 57.4 | 19.9 | 12.9 |
| WHARF | 16 | 55.2 | 22.4 | 12.4 |
| HARBOR | 10 | 55.0 | 23.4 | 13.8 |
| FACTORY | 17 | 50.0 | 22.7 | 14.2 |
| FORTRESS | 16 | 50.0 | 22.8 | 13.2 |
| RESIDENCE | 5 | 50.0 | 24.4 | 12.6 |
| CITY_HALL | 4 | 50.0 | 24.5 | 15.0 |
| SMALL_INDIGO_PLANT | 200 | 25.0 | 0.0 | 3.6 |
| LARGE_WAREHOUSE | 5 | 40.0 | 24.6 | 12.6 |
| COFFEE_ROASTER | 113 | 30.8 | 17.4 | 10.7 |
| SMALL_MARKET | 100 | 30.8 | 19.2 | 2.0 |
| TOBACCO_STORAGE | 142 | 26.2 | 22.1 | 7.9 |
| LARGE_SUGAR_MILL | 100 | 25.3 | 24.7 | 5.4 |
| HOSPICE | 89 | 24.3 | 25.5 | 11.2 |
| LARGE_MARKET | 40 | 23.8 | 25.3 | 11.5 |
| OFFICE | 13 | 23.1 | 25.1 | 14.8 |
| SMALL_WAREHOUSE | 91 | 21.1 | 28.3 | 8.5 |
| CONSTRUCTION_HUT | 94 | 21.1 | 28.5 | 9.3 |
| HACIENDA | 97 | 21.0 | 28.8 | 6.7 |
| SMALL_SUGAR_MILL | 100 | 19.7 | 30.3 | 3.6 |
| LARGE_INDIGO_PLANT | 100 | 18.2 | 31.8 | 1.4 |

## First building bought

| building | player-games | win % |
|---|---|---|
| LARGE_INDIGO_PLANT | 97 | 18.7 |
| SMALL_MARKET | 39 | 41.0 |
| SMALL_INDIGO_PLANT | 28 | 20.8 |
| LARGE_SUGAR_MILL | 23 | 30.4 |
| TOBACCO_STORAGE | 9 | 22.2 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 48 | 28.8 |
| COFFEE | 39 | 22.6 |
| INDIGO | 36 | 11.1 |
| TOBACCO | 35 | 21.0 |
| SUGAR | 30 | 26.7 |
| QUARRY | 12 | 66.7 |

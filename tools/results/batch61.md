# Self-play results: 80 games, 4 players

- average length: 15.6 rounds, 722 s per game
- game ended by: end of workers 61, end of export points 15, end of building spaces 4
- average winning score: 42.2
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 160 | 10.4 | 33.9 |
| v59 | 160 | 39.6 | 38.6 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 13.5 | 34.9 |
| 1 | 16.0 | 36.0 |
| 2 | 35.2 | 36.6 |
| 3 | 35.2 | 37.3 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 41.54 | 34.10 |
| VP from shipping | 21.78 | 19.96 |
| VP from buildings | 15.32 | 12.98 |
| large building bonus VP | 4.44 | 1.17 |
| doubloons left | 2.32 | 2.21 |
| buildings | 7.51 | 7.11 |
| large buildings | 0.76 | 0.25 |
| plantations | 9.24 | 9.18 |
| quarries | 0.43 | 0.48 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 67 | 46.3 | 38.2 |
| balanced | 112 | 21.1 | 35.4 |
| shipper (>60% shipping) | 141 | 18.0 | 35.9 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 218 | 14.4 |
| 1 | 81 | 42.0 |
| 2 | 18 | 63.9 |
| 3+ | 3 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.79 / 0.97 | 0.87 / 0.96 | 0.74 / 0.90 | 2.40 / 2.82 |
| CAPTAIN | 0.59 / 0.58 | 1.07 / 1.02 | 1.00 / 1.04 | 2.66 / 2.64 |
| CRAFTSMAN | 0.81 / 0.77 | 0.71 / 0.87 | 0.64 / 0.46 | 2.16 / 2.10 |
| MAYOR | 0.90 / 0.90 | 1.01 / 0.85 | 0.67 / 0.61 | 2.58 / 2.35 |
| PROSPECTOR | 0.65 / 0.71 | 0.65 / 0.79 | 0.33 / 0.34 | 1.63 / 1.85 |
| SETTLER | 0.69 / 0.66 | 0.67 / 0.75 | 0.43 / 0.49 | 1.79 / 1.90 |
| TRADER | 0.56 / 0.42 | 1.02 / 0.76 | 0.75 / 0.71 | 2.33 / 1.89 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| CAPTAIN | 15 | 43.3 |
| TRADER | 6 | 33.3 |
| SETTLER | 48 | 29.2 |
| MAYOR | 75 | 26.7 |
| CRAFTSMAN | 57 | 26.6 |
| PROSPECTOR | 51 | 22.9 |
| BUILDER | 68 | 15.7 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| RESIDENCE | 13 | 65.4 | 23.3 | 13.5 |
| CUSTOMS_HOUSE | 10 | 60.0 | 23.9 | 15.3 |
| GUILD_HALL | 52 | 51.0 | 20.0 | 12.7 |
| FORTRESS | 38 | 51.3 | 21.5 | 13.0 |
| WHARF | 25 | 50.0 | 22.9 | 13.3 |
| SMALL_INDIGO_PLANT | 320 | 25.0 | 0.0 | 2.4 |
| CITY_HALL | 13 | 42.3 | 24.3 | 14.3 |
| COFFEE_ROASTER | 160 | 32.2 | 17.8 | 9.6 |
| LARGE_MARKET | 83 | 32.3 | 22.4 | 4.5 |
| TOBACCO_STORAGE | 236 | 26.8 | 19.8 | 8.7 |
| LARGE_WAREHOUSE | 13 | 30.8 | 24.8 | 13.7 |
| SMALL_SUGAR_MILL | 159 | 27.0 | 23.0 | 3.4 |
| FACTORY | 82 | 27.4 | 24.2 | 13.2 |
| SMALL_WAREHOUSE | 151 | 25.7 | 24.4 | 8.5 |
| OFFICE | 63 | 25.7 | 24.8 | 14.9 |
| HACIENDA | 157 | 23.6 | 26.4 | 5.6 |
| LARGE_INDIGO_PLANT | 160 | 22.0 | 28.0 | 6.1 |
| HOSPICE | 140 | 21.4 | 27.8 | 11.3 |
| LARGE_SUGAR_MILL | 160 | 20.5 | 29.5 | 5.8 |
| CONSTRUCTION_HUT | 91 | 17.2 | 28.1 | 7.0 |
| SMALL_MARKET | 160 | 18.1 | 31.9 | 1.1 |
| HARBOR | 23 | 8.7 | 26.3 | 13.4 |
| UNIVERSITY | 3 | 0.0 | 25.2 | 16.0 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 160 | 18.1 |
| SMALL_INDIGO_PLANT | 136 | 32.7 |
| LARGE_SUGAR_MILL | 11 | 36.4 |
| LARGE_MARKET | 5 | 20.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 74 | 32.9 |
| CORN | 63 | 18.0 |
| INDIGO | 51 | 29.7 |
| SUGAR | 48 | 30.9 |
| COFFEE | 45 | 14.4 |
| TOBACCO | 39 | 20.1 |

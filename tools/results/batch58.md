# Self-play results: 80 games, 4 players

- average length: 15.3 rounds, 661 s per game
- game ended by: end of workers 62, end of export points 14, end of building spaces 4
- average winning score: 41.9
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v51 | 80 | 13.5 | 35.7 |
| v57 | 80 | 30.2 | 37.1 |
| v59 | 80 | 30.8 | 37.5 |
| v61 | 80 | 25.4 | 36.8 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 25.8 | 36.5 |
| 1 | 24.0 | 36.6 |
| 2 | 29.8 | 36.9 |
| 3 | 20.4 | 37.1 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 41.72 | 34.85 |
| VP from shipping | 20.62 | 20.35 |
| VP from buildings | 16.06 | 13.19 |
| large building bonus VP | 5.04 | 1.31 |
| doubloons left | 2.08 | 1.88 |
| buildings | 7.72 | 7.15 |
| large buildings | 0.90 | 0.27 |
| plantations | 8.80 | 9.01 |
| quarries | 0.60 | 0.39 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 75 | 43.8 | 39.7 |
| balanced | 106 | 25.5 | 35.7 |
| shipper (>60% shipping) | 139 | 14.5 | 36.0 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 208 | 12.4 |
| 1 | 84 | 45.0 |
| 2 | 24 | 51.4 |
| 3+ | 4 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.94 / 0.91 | 0.80 / 1.01 | 0.76 / 0.87 | 2.50 / 2.80 |
| CAPTAIN | 0.57 / 0.58 | 1.03 / 1.10 | 0.92 / 1.03 | 2.52 / 2.72 |
| CRAFTSMAN | 0.67 / 0.86 | 0.73 / 0.90 | 0.49 / 0.49 | 1.89 / 2.24 |
| MAYOR | 0.98 / 0.84 | 1.18 / 0.80 | 0.70 / 0.61 | 2.86 / 2.25 |
| PROSPECTOR | 0.49 / 0.74 | 0.69 / 0.72 | 0.36 / 0.28 | 1.53 / 1.74 |
| SETTLER | 0.81 / 0.63 | 0.44 / 0.77 | 0.41 / 0.41 | 1.67 / 1.81 |
| TRADER | 0.54 / 0.43 | 1.12 / 0.70 | 0.72 / 0.65 | 2.39 / 1.78 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| MAYOR | 77 | 38.1 |
| SETTLER | 44 | 26.5 |
| CAPTAIN | 19 | 21.1 |
| BUILDER | 77 | 20.3 |
| CRAFTSMAN | 66 | 20.2 |
| PROSPECTOR | 36 | 16.7 |
| TRADER | 1 | 0.0 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| GUILD_HALL | 57 | 59.1 | 17.6 | 12.2 |
| FORTRESS | 43 | 54.3 | 20.5 | 13.2 |
| CUSTOMS_HOUSE | 14 | 45.2 | 24.1 | 15.4 |
| COFFEE_ROASTER | 159 | 35.1 | 15.0 | 9.1 |
| CITY_HALL | 18 | 40.7 | 24.1 | 14.5 |
| TOBACCO_STORAGE | 238 | 27.2 | 18.5 | 8.3 |
| RESIDENCE | 12 | 31.9 | 24.7 | 14.5 |
| HARBOR | 40 | 31.2 | 24.1 | 12.9 |
| SMALL_MARKET | 160 | 28.4 | 21.6 | 1.0 |
| FACTORY | 67 | 27.6 | 24.3 | 12.0 |
| WHARF | 39 | 26.5 | 24.8 | 13.4 |
| OFFICE | 54 | 25.6 | 24.9 | 14.8 |
| LARGE_WAREHOUSE | 13 | 25.6 | 25.0 | 12.5 |
| SMALL_WAREHOUSE | 156 | 25.2 | 24.8 | 8.4 |
| SMALL_SUGAR_MILL | 160 | 24.8 | 25.2 | 3.3 |
| HACIENDA | 160 | 22.8 | 27.2 | 5.7 |
| LARGE_MARKET | 82 | 21.3 | 26.3 | 4.6 |
| UNIVERSITY | 5 | 20.0 | 25.1 | 15.4 |
| LARGE_INDIGO_PLANT | 160 | 22.2 | 27.8 | 6.4 |
| CONSTRUCTION_HUT | 82 | 19.1 | 27.0 | 7.1 |
| HOSPICE | 143 | 20.2 | 28.9 | 11.6 |
| LARGE_SUGAR_MILL | 159 | 17.4 | 32.5 | 5.7 |
| SMALL_INDIGO_PLANT | 319 | 24.8 | 100.0 | 2.1 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 160 | 28.4 |
| SMALL_INDIGO_PLANT | 148 | 21.6 |
| LARGE_SUGAR_MILL | 6 | 16.7 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 78 | 29.1 |
| CORN | 74 | 23.4 |
| TOBACCO | 63 | 23.5 |
| INDIGO | 48 | 15.6 |
| COFFEE | 37 | 25.2 |
| SUGAR | 20 | 41.7 |

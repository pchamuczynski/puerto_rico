# Self-play results: 80 games, 4 players

- average length: 15.8 rounds, 834 s per game
- game ended by: end of workers 65, end of export points 12, end of building spaces 3
- average winning score: 40.7
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 80 | 24.2 | 34.9 |
| v30 | 80 | 20.6 | 35.1 |
| v33 | 80 | 25.4 | 36.0 |
| v34 | 80 | 29.8 | 35.9 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 29.8 | 35.2 |
| 1 | 19.2 | 35.0 |
| 2 | 25.6 | 35.4 |
| 3 | 25.4 | 36.1 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 40.47 | 33.43 |
| VP from shipping | 20.66 | 18.72 |
| VP from buildings | 15.50 | 13.26 |
| large building bonus VP | 4.30 | 1.46 |
| doubloons left | 2.04 | 2.29 |
| buildings | 7.61 | 7.08 |
| large buildings | 0.72 | 0.31 |
| plantations | 8.97 | 9.27 |
| quarries | 0.49 | 0.39 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 83 | 40.0 | 36.0 |
| balanced | 109 | 16.4 | 35.2 |
| shipper (>60% shipping) | 128 | 22.7 | 35.3 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 199 | 14.7 |
| 1 | 106 | 40.9 |
| 2 | 14 | 46.4 |
| 3+ | 1 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.71 / 0.95 | 0.92 / 0.94 | 0.75 / 0.83 | 2.38 / 2.73 |
| CAPTAIN | 0.76 / 0.60 | 1.11 / 0.91 | 0.92 / 1.07 | 2.79 / 2.57 |
| CRAFTSMAN | 0.73 / 0.73 | 0.72 / 0.95 | 0.58 / 0.50 | 2.02 / 2.18 |
| MAYOR | 0.84 / 0.82 | 0.84 / 0.90 | 0.61 / 0.71 | 2.28 / 2.43 |
| PROSPECTOR | 0.74 / 0.76 | 0.76 / 0.78 | 0.49 / 0.39 | 1.99 / 1.93 |
| SETTLER | 0.63 / 0.63 | 0.71 / 0.72 | 0.50 / 0.59 | 1.84 / 1.94 |
| TRADER | 0.60 / 0.51 | 0.95 / 0.80 | 0.92 / 0.75 | 2.47 / 2.06 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| MAYOR | 58 | 32.8 |
| SETTLER | 50 | 28.7 |
| PROSPECTOR | 68 | 24.8 |
| CRAFTSMAN | 42 | 23.8 |
| BUILDER | 54 | 20.4 |
| CAPTAIN | 37 | 18.5 |
| TRADER | 11 | 18.2 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| GUILD_HALL | 49 | 53.1 | 19.9 | 12.6 |
| CUSTOMS_HOUSE | 16 | 43.8 | 24.0 | 14.6 |
| FORTRESS | 42 | 40.1 | 22.7 | 12.8 |
| COFFEE_ROASTER | 161 | 31.4 | 18.6 | 9.3 |
| UNIVERSITY | 11 | 36.4 | 24.6 | 17.5 |
| FACTORY | 67 | 33.8 | 22.7 | 13.4 |
| LARGE_WAREHOUSE | 15 | 33.3 | 24.6 | 13.0 |
| CITY_HALL | 14 | 32.1 | 24.7 | 14.3 |
| RESIDENCE | 16 | 31.2 | 24.7 | 14.1 |
| OFFICE | 62 | 29.8 | 23.8 | 14.5 |
| SMALL_WAREHOUSE | 147 | 27.9 | 22.5 | 9.5 |
| SMALL_MARKET | 160 | 27.3 | 22.7 | 1.4 |
| WHARF | 32 | 28.1 | 24.7 | 13.6 |
| TOBACCO_STORAGE | 235 | 25.6 | 23.3 | 8.4 |
| LARGE_INDIGO_PLANT | 160 | 25.5 | 24.5 | 6.3 |
| CONSTRUCTION_HUT | 71 | 25.4 | 24.9 | 7.1 |
| SMALL_INDIGO_PLANT | 316 | 25.0 | 25.0 | 3.1 |
| HARBOR | 40 | 24.6 | 25.1 | 13.3 |
| HACIENDA | 147 | 23.5 | 26.3 | 6.4 |
| LARGE_SUGAR_MILL | 159 | 21.8 | 28.2 | 5.0 |
| HOSPICE | 146 | 21.0 | 28.4 | 11.9 |
| LARGE_MARKET | 89 | 19.5 | 27.1 | 5.4 |
| SMALL_SUGAR_MILL | 160 | 21.1 | 28.9 | 4.8 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 158 | 27.6 |
| SMALL_INDIGO_PLANT | 103 | 23.8 |
| LARGE_SUGAR_MILL | 31 | 24.2 |
| LARGE_MARKET | 20 | 14.2 |
| COFFEE_ROASTER | 6 | 25.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 69 | 27.5 |
| QUARRY | 67 | 27.4 |
| COFFEE | 59 | 18.4 |
| SUGAR | 49 | 18.4 |
| TOBACCO | 48 | 29.9 |
| INDIGO | 28 | 30.4 |

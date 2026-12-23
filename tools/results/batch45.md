# Self-play results: 80 games, 4 players

- average length: 15.9 rounds, 809 s per game
- game ended by: end of workers 69, end of export points 7, end of building spaces 4
- average winning score: 40.3
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 80 | 27.5 | 36.3 |
| v37 | 80 | 25.0 | 35.7 |
| v38 | 80 | 20.6 | 34.3 |
| v39 | 80 | 26.9 | 34.8 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 15.0 | 34.6 |
| 1 | 23.1 | 34.5 |
| 2 | 26.9 | 35.7 |
| 3 | 35.0 | 36.3 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.48 | 33.72 |
| VP from shipping | 19.08 | 19.01 |
| VP from buildings | 15.86 | 13.13 |
| large building bonus VP | 4.54 | 1.58 |
| doubloons left | 2.71 | 2.15 |
| buildings | 7.62 | 7.06 |
| large buildings | 0.80 | 0.31 |
| plantations | 8.83 | 9.19 |
| quarries | 0.57 | 0.36 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 79 | 41.1 | 37.1 |
| balanced | 122 | 23.0 | 34.6 |
| shipper (>60% shipping) | 119 | 16.4 | 34.8 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 206 | 14.6 |
| 1 | 86 | 37.2 |
| 2 | 27 | 63.0 |
| 3+ | 1 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.72 / 0.96 | 0.93 / 0.88 | 0.60 / 0.97 | 2.25 / 2.81 |
| CAPTAIN | 0.59 / 0.58 | 1.09 / 1.03 | 0.87 / 1.08 | 2.55 / 2.69 |
| CRAFTSMAN | 0.78 / 0.72 | 0.82 / 0.90 | 0.36 / 0.57 | 1.95 / 2.18 |
| MAYOR | 0.82 / 0.82 | 0.97 / 0.84 | 0.86 / 0.67 | 2.64 / 2.33 |
| PROSPECTOR | 0.82 / 0.78 | 0.75 / 0.82 | 0.54 / 0.39 | 2.10 / 2.00 |
| SETTLER | 0.80 / 0.60 | 0.49 / 0.75 | 0.62 / 0.51 | 1.92 / 1.86 |
| TRADER | 0.47 / 0.54 | 0.95 / 0.79 | 0.94 / 0.74 | 2.37 / 2.06 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 49 | 35.7 |
| CAPTAIN | 23 | 28.3 |
| PROSPECTOR | 67 | 27.6 |
| TRADER | 16 | 25.0 |
| MAYOR | 63 | 23.8 |
| BUILDER | 62 | 21.0 |
| CRAFTSMAN | 40 | 13.8 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| FORTRESS | 44 | 62.5 | 19.0 | 13.6 |
| CUSTOMS_HOUSE | 12 | 50.0 | 24.0 | 15.3 |
| UNIVERSITY | 4 | 50.0 | 24.7 | 15.8 |
| SMALL_INDIGO_PLANT | 320 | 25.0 | 0.0 | 2.9 |
| CITY_HALL | 13 | 46.2 | 24.1 | 15.2 |
| GUILD_HALL | 54 | 41.7 | 21.6 | 12.6 |
| FACTORY | 77 | 33.1 | 22.4 | 13.2 |
| RESIDENCE | 20 | 35.0 | 24.3 | 14.2 |
| COFFEE_ROASTER | 161 | 30.1 | 19.8 | 9.7 |
| WHARF | 35 | 32.9 | 24.0 | 13.4 |
| OFFICE | 55 | 30.0 | 24.0 | 14.5 |
| LARGE_WAREHOUSE | 10 | 30.0 | 24.8 | 14.5 |
| LARGE_MARKET | 96 | 28.1 | 23.7 | 4.7 |
| HARBOR | 26 | 28.8 | 24.7 | 14.0 |
| TOBACCO_STORAGE | 234 | 25.4 | 23.8 | 8.1 |
| LARGE_SUGAR_MILL | 160 | 25.3 | 24.7 | 5.0 |
| SMALL_WAREHOUSE | 147 | 24.8 | 25.1 | 9.5 |
| SMALL_MARKET | 160 | 24.1 | 25.9 | 1.2 |
| HACIENDA | 152 | 23.0 | 26.8 | 6.7 |
| CONSTRUCTION_HUT | 63 | 19.8 | 26.3 | 7.5 |
| LARGE_INDIGO_PLANT | 160 | 21.6 | 28.4 | 6.6 |
| HOSPICE | 146 | 20.9 | 28.4 | 11.2 |
| SMALL_SUGAR_MILL | 160 | 20.6 | 29.4 | 4.3 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 159 | 23.6 |
| SMALL_INDIGO_PLANT | 113 | 25.2 |
| LARGE_SUGAR_MILL | 25 | 38.0 |
| LARGE_MARKET | 15 | 26.7 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 66 | 37.9 |
| CORN | 63 | 17.5 |
| TOBACCO | 56 | 26.8 |
| COFFEE | 55 | 17.3 |
| SUGAR | 48 | 24.0 |
| INDIGO | 32 | 25.0 |

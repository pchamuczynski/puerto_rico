# Self-play results: 80 games, 4 players

- average length: 15.8 rounds, 857 s per game
- game ended by: end of workers 67, end of export points 11, end of building spaces 2
- average winning score: 38.9
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 80 | 26.9 | 35.1 |
| v30 | 80 | 33.5 | 34.0 |
| v31 | 80 | 11.0 | 32.8 |
| v32 | 80 | 28.5 | 33.8 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 22.9 | 34.0 |
| 1 | 19.4 | 32.7 |
| 2 | 22.9 | 34.3 |
| 3 | 34.8 | 34.7 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 38.57 | 32.11 |
| VP from shipping | 18.36 | 17.98 |
| VP from buildings | 15.71 | 12.88 |
| large building bonus VP | 4.51 | 1.25 |
| doubloons left | 2.24 | 2.39 |
| buildings | 7.66 | 6.94 |
| large buildings | 0.79 | 0.25 |
| plantations | 8.89 | 9.24 |
| quarries | 0.60 | 0.43 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 87 | 40.8 | 35.0 |
| balanced | 119 | 22.8 | 33.2 |
| shipper (>60% shipping) | 114 | 15.2 | 33.9 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 215 | 13.5 |
| 1 | 85 | 44.7 |
| 2 | 17 | 64.7 |
| 3+ | 3 | 66.7 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.75 / 0.90 | 0.93 / 0.88 | 0.70 / 0.94 | 2.38 / 2.71 |
| CAPTAIN | 0.63 / 0.62 | 1.11 / 0.97 | 0.91 / 1.00 | 2.65 / 2.59 |
| CRAFTSMAN | 0.74 / 0.75 | 0.83 / 0.82 | 0.46 / 0.47 | 2.03 / 2.04 |
| MAYOR | 0.84 / 0.81 | 0.80 / 0.91 | 0.88 / 0.66 | 2.52 / 2.38 |
| PROSPECTOR | 0.82 / 0.75 | 0.81 / 0.84 | 0.46 / 0.42 | 2.09 / 2.01 |
| SETTLER | 0.74 / 0.62 | 0.60 / 0.76 | 0.53 / 0.55 | 1.87 / 1.94 |
| TRADER | 0.47 / 0.54 | 0.92 / 0.81 | 0.85 / 0.77 | 2.25 / 2.13 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 60 | 36.7 |
| CAPTAIN | 24 | 27.1 |
| PROSPECTOR | 61 | 26.2 |
| TRADER | 18 | 22.2 |
| MAYOR | 64 | 21.6 |
| BUILDER | 48 | 19.4 |
| CRAFTSMAN | 45 | 18.5 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| GUILD_HALL | 50 | 59.0 | 18.7 | 11.8 |
| FORTRESS | 42 | 54.8 | 20.5 | 13.1 |
| RESIDENCE | 14 | 53.6 | 23.7 | 15.1 |
| LARGE_WAREHOUSE | 6 | 50.0 | 24.5 | 13.3 |
| SMALL_MARKET | 160 | 31.8 | 18.2 | 1.4 |
| HARBOR | 35 | 35.7 | 23.7 | 13.6 |
| TOBACCO_STORAGE | 231 | 27.1 | 19.7 | 8.3 |
| WHARF | 35 | 30.0 | 24.4 | 13.2 |
| OFFICE | 70 | 29.3 | 23.8 | 14.2 |
| COFFEE_ROASTER | 154 | 27.4 | 22.8 | 9.3 |
| CITY_HALL | 12 | 29.2 | 24.8 | 14.6 |
| LARGE_INDIGO_PLANT | 160 | 26.5 | 23.5 | 6.2 |
| FACTORY | 81 | 26.5 | 24.5 | 13.0 |
| CUSTOMS_HOUSE | 10 | 25.0 | 25.0 | 14.6 |
| HOSPICE | 148 | 24.4 | 25.5 | 10.8 |
| LARGE_SUGAR_MILL | 159 | 24.1 | 25.9 | 4.7 |
| SMALL_WAREHOUSE | 141 | 24.0 | 25.8 | 9.3 |
| SMALL_SUGAR_MILL | 160 | 23.2 | 26.8 | 5.0 |
| LARGE_MARKET | 78 | 21.6 | 26.1 | 4.6 |
| CONSTRUCTION_HUT | 68 | 21.1 | 26.1 | 6.7 |
| UNIVERSITY | 5 | 20.0 | 25.1 | 16.2 |
| HACIENDA | 150 | 19.4 | 29.9 | 7.1 |
| SMALL_INDIGO_PLANT | 317 | 24.6 | 66.7 | 3.2 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 160 | 31.8 |
| SMALL_INDIGO_PLANT | 97 | 21.8 |
| LARGE_SUGAR_MILL | 40 | 12.5 |
| LARGE_MARKET | 15 | 6.7 |
| TOBACCO_STORAGE | 6 | 33.3 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 74 | 37.8 |
| CORN | 61 | 18.6 |
| SUGAR | 61 | 19.7 |
| COFFEE | 43 | 25.6 |
| TOBACCO | 42 | 28.6 |
| INDIGO | 39 | 14.5 |

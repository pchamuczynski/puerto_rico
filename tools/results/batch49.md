# Self-play results: 80 games, 4 players

- average length: 15.7 rounds, 898 s per game
- game ended by: end of workers 66, end of export points 10, end of building spaces 4
- average winning score: 38.1
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 80 | 34.8 | 34.5 |
| v40 | 80 | 21.0 | 33.4 |
| v42 | 80 | 22.5 | 33.8 |
| v44 | 80 | 21.7 | 33.2 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 31.7 | 34.3 |
| 1 | 9.8 | 31.5 |
| 2 | 31.9 | 34.3 |
| 3 | 26.7 | 34.7 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 37.41 | 32.14 |
| VP from shipping | 17.61 | 18.42 |
| VP from buildings | 15.47 | 12.77 |
| large building bonus VP | 4.32 | 0.96 |
| doubloons left | 2.80 | 2.29 |
| buildings | 7.46 | 6.99 |
| large buildings | 0.80 | 0.21 |
| plantations | 8.85 | 9.30 |
| quarries | 0.55 | 0.41 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 93 | 41.0 | 34.2 |
| balanced | 102 | 19.6 | 32.4 |
| shipper (>60% shipping) | 125 | 17.5 | 34.5 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 227 | 15.1 |
| 1 | 66 | 43.4 |
| 2 | 23 | 58.7 |
| 3+ | 4 | 87.5 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.76 / 0.91 | 0.86 / 0.91 | 0.72 / 0.92 | 2.34 / 2.74 |
| CAPTAIN | 0.57 / 0.61 | 0.86 / 1.03 | 0.86 / 1.00 | 2.30 / 2.64 |
| CRAFTSMAN | 0.70 / 0.69 | 0.77 / 0.85 | 0.48 / 0.45 | 1.95 / 1.99 |
| MAYOR | 0.72 / 0.86 | 1.19 / 0.82 | 0.68 / 0.66 | 2.58 / 2.34 |
| PROSPECTOR | 0.88 / 0.75 | 0.70 / 0.83 | 0.41 / 0.40 | 1.98 / 1.98 |
| SETTLER | 0.82 / 0.68 | 0.59 / 0.73 | 0.59 / 0.57 | 2.01 / 1.98 |
| TRADER | 0.55 / 0.51 | 1.02 / 0.82 | 0.85 / 0.70 | 2.43 / 2.04 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| CRAFTSMAN | 41 | 34.1 |
| PROSPECTOR | 69 | 32.4 |
| SETTLER | 50 | 27.7 |
| BUILDER | 46 | 23.9 |
| MAYOR | 61 | 18.0 |
| CAPTAIN | 34 | 17.2 |
| TRADER | 19 | 10.5 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| GUILD_HALL | 48 | 62.2 | 18.4 | 12.1 |
| CUSTOMS_HOUSE | 9 | 61.1 | 24.0 | 15.1 |
| CITY_HALL | 17 | 50.0 | 23.6 | 14.2 |
| FORTRESS | 37 | 46.8 | 22.1 | 12.8 |
| RESIDENCE | 13 | 38.5 | 24.4 | 14.8 |
| COFFEE_ROASTER | 159 | 30.6 | 19.5 | 9.6 |
| TOBACCO_STORAGE | 238 | 27.6 | 17.5 | 8.0 |
| HARBOR | 30 | 31.1 | 24.4 | 13.7 |
| SMALL_MARKET | 160 | 28.3 | 21.7 | 1.4 |
| LARGE_WAREHOUSE | 16 | 31.2 | 24.7 | 13.8 |
| FACTORY | 64 | 29.7 | 23.8 | 13.1 |
| LARGE_MARKET | 99 | 26.9 | 24.1 | 4.9 |
| CONSTRUCTION_HUT | 59 | 23.7 | 25.3 | 8.1 |
| SMALL_SUGAR_MILL | 160 | 24.2 | 25.8 | 4.9 |
| WHARF | 33 | 22.7 | 25.3 | 13.2 |
| LARGE_INDIGO_PLANT | 160 | 23.3 | 26.7 | 6.2 |
| HOSPICE | 137 | 23.0 | 26.5 | 11.2 |
| OFFICE | 69 | 21.7 | 25.9 | 14.4 |
| SMALL_WAREHOUSE | 143 | 21.9 | 27.5 | 9.4 |
| LARGE_SUGAR_MILL | 160 | 20.7 | 29.3 | 5.0 |
| HACIENDA | 152 | 18.6 | 30.8 | 7.6 |
| UNIVERSITY | 1 | 0.0 | 25.1 | 13.0 |
| SMALL_INDIGO_PLANT | 318 | 24.5 | 100.0 | 3.1 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 160 | 28.3 |
| SMALL_INDIGO_PLANT | 84 | 23.0 |
| LARGE_SUGAR_MILL | 41 | 26.8 |
| LARGE_MARKET | 23 | 14.5 |
| TOBACCO_STORAGE | 10 | 10.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 65 | 16.9 |
| SUGAR | 65 | 25.4 |
| QUARRY | 64 | 31.8 |
| COFFEE | 56 | 15.8 |
| TOBACCO | 48 | 37.2 |
| INDIGO | 22 | 25.0 |

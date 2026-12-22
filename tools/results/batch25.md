# Self-play results: 50 games, 4 players

- average length: 15.4 rounds, 694 s per game
- game ended by: end of workers 44, end of export points 4, end of building spaces 2
- average winning score: 38.8
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v15 | 50 | 11.3 | 33.8 |
| v16 | 50 | 40.3 | 35.5 |
| v21 | 50 | 21.0 | 34.2 |
| v22 | 50 | 27.3 | 33.7 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 21.3 | 34.7 |
| 1 | 25.7 | 33.5 |
| 2 | 30.3 | 35.3 |
| 3 | 22.7 | 33.8 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 37.37 | 33.00 |
| VP from shipping | 19.05 | 18.94 |
| VP from buildings | 14.58 | 12.80 |
| large building bonus VP | 3.73 | 1.26 |
| doubloons left | 2.52 | 2.97 |
| buildings | 7.45 | 7.01 |
| large buildings | 0.70 | 0.29 |
| plantations | 9.00 | 9.06 |
| quarries | 0.53 | 0.42 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 51 | 38.9 | 33.9 |
| balanced | 77 | 22.3 | 35.1 |
| shipper (>60% shipping) | 72 | 18.1 | 33.8 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 131 | 14.5 |
| 1 | 57 | 40.4 |
| 2 | 10 | 70.0 |
| 3+ | 2 | 50.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 1.00 / 0.91 | 0.80 / 0.88 | 0.78 / 0.71 | 2.58 / 2.51 |
| CAPTAIN | 0.57 / 0.65 | 1.17 / 0.99 | 0.85 / 0.96 | 2.58 / 2.61 |
| CRAFTSMAN | 0.57 / 0.81 | 0.77 / 0.94 | 0.52 / 0.48 | 1.85 / 2.23 |
| MAYOR | 1.03 / 0.74 | 0.95 / 0.81 | 0.60 / 0.63 | 2.58 / 2.19 |
| PROSPECTOR | 0.63 / 0.71 | 0.63 / 0.74 | 0.40 / 0.44 | 1.67 / 1.89 |
| SETTLER | 0.67 / 0.66 | 0.70 / 0.72 | 0.50 / 0.49 | 1.87 / 1.86 |
| TRADER | 0.53 / 0.51 | 0.98 / 0.92 | 0.68 / 0.75 | 2.20 / 2.18 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 30 | 36.7 |
| BUILDER | 49 | 31.0 |
| PROSPECTOR | 43 | 24.8 |
| MAYOR | 40 | 24.6 |
| CAPTAIN | 14 | 20.2 |
| CRAFTSMAN | 21 | 2.4 |
| TRADER | 3 | 0.0 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| FORTRESS | 24 | 58.3 | 20.5 | 11.8 |
| CUSTOMS_HOUSE | 8 | 50.0 | 24.0 | 14.6 |
| SMALL_INDIGO_PLANT | 200 | 25.0 | 0.0 | 3.9 |
| GUILD_HALL | 29 | 44.8 | 21.6 | 12.6 |
| RESIDENCE | 14 | 42.9 | 23.7 | 13.1 |
| WHARF | 11 | 40.9 | 24.1 | 14.4 |
| HARBOR | 8 | 37.5 | 24.5 | 14.8 |
| CITY_HALL | 8 | 37.5 | 24.5 | 14.1 |
| OFFICE | 15 | 35.6 | 24.1 | 14.1 |
| SMALL_WAREHOUSE | 95 | 29.3 | 21.1 | 8.0 |
| FACTORY | 30 | 31.1 | 23.9 | 13.5 |
| COFFEE_ROASTER | 124 | 27.2 | 21.5 | 9.9 |
| SMALL_MARKET | 100 | 26.5 | 23.5 | 1.1 |
| HACIENDA | 96 | 24.0 | 26.0 | 7.1 |
| HOSPICE | 83 | 23.5 | 26.1 | 11.4 |
| LARGE_SUGAR_MILL | 99 | 23.6 | 26.4 | 6.7 |
| SMALL_SUGAR_MILL | 100 | 23.5 | 26.5 | 3.8 |
| LARGE_WAREHOUSE | 4 | 20.8 | 25.1 | 14.8 |
| LARGE_INDIGO_PLANT | 100 | 22.0 | 28.0 | 1.1 |
| TOBACCO_STORAGE | 143 | 23.0 | 30.1 | 8.1 |
| CONSTRUCTION_HUT | 84 | 20.8 | 28.0 | 10.3 |
| LARGE_MARKET | 52 | 19.6 | 26.9 | 8.8 |
| UNIVERSITY | 2 | 0.0 | 25.3 | 15.0 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 97 | 26.8 |
| LARGE_INDIGO_PLANT | 96 | 21.9 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 50 | 34.3 |
| INDIGO | 49 | 21.4 |
| CORN | 44 | 21.6 |
| COFFEE | 35 | 22.9 |
| TOBACCO | 16 | 18.8 |
| SUGAR | 6 | 30.6 |

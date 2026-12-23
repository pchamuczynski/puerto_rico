# Self-play results: 50 games, 4 players

- average length: 15.2 rounds, 728 s per game
- game ended by: end of workers 42, end of export points 6, end of building spaces 2
- average winning score: 39.5
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v16 | 100 | 22.8 | 33.2 |
| v29 | 100 | 27.2 | 34.6 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 25.0 | 32.8 |
| 1 | 26.7 | 33.8 |
| 2 | 20.7 | 34.6 |
| 3 | 27.7 | 34.5 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.48 | 31.88 |
| VP from shipping | 19.80 | 18.50 |
| VP from buildings | 15.24 | 12.34 |
| large building bonus VP | 4.44 | 1.03 |
| doubloons left | 2.89 | 2.74 |
| buildings | 7.56 | 6.95 |
| large buildings | 0.78 | 0.24 |
| plantations | 9.02 | 9.38 |
| quarries | 0.63 | 0.34 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 48 | 42.4 | 35.4 |
| balanced | 62 | 18.5 | 32.4 |
| shipper (>60% shipping) | 90 | 20.2 | 34.2 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 141 | 17.1 |
| 1 | 41 | 31.7 |
| 2 | 18 | 71.3 |
| 3+ | 0 | 0.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.83 / 1.05 | 0.85 / 1.00 | 0.46 / 0.79 | 2.15 / 2.84 |
| CAPTAIN | 0.63 / 0.64 | 1.04 / 0.93 | 1.00 / 0.77 | 2.67 / 2.34 |
| CRAFTSMAN | 0.81 / 0.77 | 0.76 / 0.90 | 0.50 / 0.50 | 2.07 / 2.17 |
| MAYOR | 0.81 / 0.75 | 0.94 / 0.77 | 0.67 / 0.64 | 2.43 / 2.17 |
| PROSPECTOR | 0.56 / 0.80 | 0.78 / 0.84 | 0.31 / 0.50 | 1.65 / 2.14 |
| SETTLER | 0.78 / 0.60 | 0.72 / 0.78 | 0.48 / 0.47 | 1.98 / 1.85 |
| TRADER | 0.57 / 0.40 | 0.91 / 0.77 | 0.81 / 0.53 | 2.30 / 1.71 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 33 | 41.9 |
| CRAFTSMAN | 26 | 24.4 |
| BUILDER | 46 | 22.8 |
| MAYOR | 37 | 21.2 |
| PROSPECTOR | 42 | 20.2 |
| CAPTAIN | 16 | 18.8 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| UNIVERSITY | 1 | 100.0 | 24.6 | 15.0 |
| CITY_HALL | 14 | 67.9 | 21.8 | 14.6 |
| GUILD_HALL | 26 | 53.8 | 20.7 | 13.1 |
| WHARF | 12 | 50.0 | 23.4 | 13.1 |
| FORTRESS | 24 | 47.2 | 22.0 | 13.2 |
| LARGE_WAREHOUSE | 2 | 50.0 | 24.7 | 12.5 |
| SMALL_INDIGO_PLANT | 199 | 25.1 | 0.0 | 2.9 |
| OFFICE | 30 | 36.1 | 23.0 | 15.0 |
| HARBOR | 11 | 36.4 | 24.3 | 12.0 |
| FACTORY | 38 | 34.2 | 22.8 | 12.9 |
| HOSPICE | 93 | 29.7 | 20.9 | 11.0 |
| CUSTOMS_HOUSE | 3 | 33.3 | 24.9 | 16.3 |
| TOBACCO_STORAGE | 140 | 26.8 | 20.8 | 8.5 |
| COFFEE_ROASTER | 102 | 27.8 | 22.1 | 9.9 |
| RESIDENCE | 10 | 28.3 | 24.8 | 13.2 |
| SMALL_MARKET | 100 | 25.8 | 24.2 | 1.1 |
| SMALL_WAREHOUSE | 95 | 25.4 | 24.6 | 7.6 |
| SMALL_SUGAR_MILL | 100 | 24.3 | 25.7 | 3.4 |
| LARGE_SUGAR_MILL | 98 | 23.8 | 26.1 | 6.0 |
| LARGE_MARKET | 41 | 22.0 | 25.8 | 7.0 |
| HACIENDA | 97 | 21.8 | 28.0 | 5.6 |
| LARGE_INDIGO_PLANT | 100 | 18.3 | 31.7 | 2.8 |
| CONSTRUCTION_HUT | 86 | 16.7 | 31.3 | 9.0 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 97 | 26.6 |
| SMALL_INDIGO_PLANT | 47 | 29.4 |
| LARGE_INDIGO_PLANT | 47 | 15.6 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| INDIGO | 52 | 21.5 |
| QUARRY | 42 | 44.8 |
| CORN | 38 | 21.1 |
| COFFEE | 30 | 20.0 |
| SUGAR | 21 | 16.7 |
| TOBACCO | 17 | 14.7 |

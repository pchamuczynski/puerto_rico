# Self-play results: 50 games, 4 players

- average length: 15.6 rounds, 783 s per game
- game ended by: end of workers 38, end of export points 10, end of building spaces 2
- average winning score: 39.9
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v16 | 100 | 23.3 | 34.9 |
| v29 | 100 | 26.7 | 35.3 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 24.7 | 34.6 |
| 1 | 23.7 | 35.1 |
| 2 | 23.3 | 35.3 |
| 3 | 28.3 | 35.4 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 38.47 | 33.70 |
| VP from shipping | 20.83 | 19.18 |
| VP from buildings | 14.42 | 13.36 |
| large building bonus VP | 3.22 | 1.16 |
| doubloons left | 2.46 | 2.53 |
| buildings | 7.46 | 7.28 |
| large buildings | 0.58 | 0.25 |
| plantations | 9.15 | 9.14 |
| quarries | 0.51 | 0.47 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 48 | 34.4 | 35.2 |
| balanced | 65 | 22.3 | 33.9 |
| shipper (>60% shipping) | 87 | 21.8 | 36.0 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 144 | 18.1 |
| 1 | 45 | 35.6 |
| 2 | 9 | 66.7 |
| 3+ | 2 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.95 / 0.91 | 0.73 / 1.04 | 0.68 / 0.85 | 2.36 / 2.81 |
| CAPTAIN | 0.64 / 0.57 | 1.05 / 1.02 | 0.86 / 1.01 | 2.56 / 2.60 |
| CRAFTSMAN | 0.80 / 0.77 | 0.76 / 0.87 | 0.56 / 0.56 | 2.12 / 2.20 |
| MAYOR | 0.80 / 0.87 | 0.90 / 0.82 | 0.66 / 0.60 | 2.36 / 2.28 |
| PROSPECTOR | 0.78 / 0.72 | 0.92 / 0.72 | 0.47 / 0.52 | 2.17 / 1.96 |
| SETTLER | 0.63 / 0.63 | 0.66 / 0.71 | 0.56 / 0.51 | 1.85 / 1.85 |
| TRADER | 0.41 / 0.52 | 0.98 / 0.82 | 0.76 / 0.63 | 2.15 / 1.97 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| BUILDER | 45 | 30.4 |
| CRAFTSMAN | 22 | 30.3 |
| PROSPECTOR | 42 | 29.8 |
| SETTLER | 33 | 22.7 |
| MAYOR | 40 | 17.9 |
| CAPTAIN | 14 | 17.9 |
| TRADER | 4 | 0.0 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CUSTOMS_HOUSE | 6 | 83.3 | 23.2 | 14.7 |
| CITY_HALL | 8 | 62.5 | 23.4 | 13.4 |
| GUILD_HALL | 24 | 54.2 | 21.0 | 12.6 |
| SMALL_INDIGO_PLANT | 199 | 25.1 | 0.0 | 3.3 |
| FORTRESS | 22 | 40.9 | 23.0 | 12.3 |
| SMALL_WAREHOUSE | 95 | 31.8 | 18.9 | 8.1 |
| OFFICE | 28 | 31.5 | 23.9 | 15.2 |
| LARGE_MARKET | 56 | 30.4 | 22.9 | 8.3 |
| HARBOR | 21 | 29.4 | 24.5 | 14.0 |
| COFFEE_ROASTER | 118 | 25.7 | 24.0 | 10.3 |
| HOSPICE | 88 | 25.9 | 24.3 | 11.8 |
| TOBACCO_STORAGE | 145 | 25.4 | 23.9 | 7.9 |
| CONSTRUCTION_HUT | 85 | 25.7 | 24.5 | 9.5 |
| HACIENDA | 97 | 23.7 | 26.2 | 6.4 |
| RESIDENCE | 9 | 22.2 | 25.1 | 13.0 |
| LARGE_WAREHOUSE | 9 | 22.2 | 25.1 | 16.4 |
| SMALL_MARKET | 100 | 23.5 | 26.5 | 1.1 |
| LARGE_SUGAR_MILL | 99 | 23.2 | 26.7 | 6.3 |
| WHARF | 16 | 18.8 | 25.5 | 13.2 |
| LARGE_INDIGO_PLANT | 100 | 21.5 | 28.5 | 2.9 |
| FACTORY | 39 | 18.8 | 26.5 | 13.5 |
| SMALL_SUGAR_MILL | 100 | 18.0 | 32.0 | 3.6 |
| UNIVERSITY | 2 | 0.0 | 25.3 | 15.0 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 99 | 23.7 |
| SMALL_INDIGO_PLANT | 46 | 26.8 |
| LARGE_INDIGO_PLANT | 45 | 20.4 |
| LARGE_MARKET | 7 | 57.1 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 47 | 26.2 |
| CORN | 37 | 23.9 |
| COFFEE | 37 | 20.7 |
| INDIGO | 34 | 23.0 |
| TOBACCO | 24 | 36.8 |
| SUGAR | 21 | 21.4 |

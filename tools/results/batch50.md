# Self-play results: 80 games, 4 players

- average length: 16.0 rounds, 998 s per game
- game ended by: end of workers 71, end of export points 5, end of building spaces 4
- average winning score: 40.3
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 80 | 27.5 | 35.6 |
| v45 | 80 | 23.1 | 35.0 |
| v46 | 80 | 26.2 | 35.3 |
| v47 | 80 | 23.1 | 35.0 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 20.0 | 35.0 |
| 1 | 19.4 | 34.8 |
| 2 | 23.8 | 34.9 |
| 3 | 36.9 | 36.3 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.97 | 33.36 |
| VP from shipping | 19.48 | 17.53 |
| VP from buildings | 15.44 | 13.54 |
| large building bonus VP | 5.04 | 2.29 |
| doubloons left | 2.36 | 2.52 |
| buildings | 7.58 | 7.18 |
| large buildings | 0.90 | 0.47 |
| plantations | 8.93 | 9.07 |
| quarries | 0.57 | 0.50 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 104 | 31.2 | 36.7 |
| balanced | 113 | 23.5 | 35.2 |
| shipper (>60% shipping) | 103 | 20.4 | 33.8 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 170 | 16.2 |
| 1 | 113 | 29.6 |
| 2 | 34 | 47.1 |
| 3+ | 3 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.77 / 0.90 | 0.97 / 0.91 | 0.91 / 0.91 | 2.65 / 2.72 |
| CAPTAIN | 0.64 / 0.60 | 0.88 / 1.03 | 0.80 / 1.09 | 2.32 / 2.72 |
| CRAFTSMAN | 0.85 / 0.72 | 0.75 / 0.88 | 0.52 / 0.47 | 2.11 / 2.07 |
| MAYOR | 0.68 / 0.88 | 0.93 / 0.83 | 0.82 / 0.76 | 2.44 / 2.47 |
| PROSPECTOR | 0.92 / 0.71 | 0.78 / 0.84 | 0.56 / 0.42 | 2.26 / 1.97 |
| SETTLER | 0.73 / 0.64 | 0.76 / 0.68 | 0.57 / 0.53 | 2.05 / 1.86 |
| TRADER | 0.42 / 0.55 | 0.93 / 0.83 | 0.78 / 0.81 | 2.13 / 2.19 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 63 | 34.1 |
| PROSPECTOR | 69 | 27.5 |
| CRAFTSMAN | 37 | 27.0 |
| BUILDER | 51 | 25.5 |
| MAYOR | 59 | 17.8 |
| CAPTAIN | 26 | 17.3 |
| TRADER | 15 | 10.0 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| FORTRESS | 55 | 46.4 | 20.6 | 13.4 |
| UNIVERSITY | 2 | 50.0 | 24.8 | 14.5 |
| WHARF | 18 | 44.4 | 23.8 | 13.7 |
| CITY_HALL | 27 | 42.6 | 23.4 | 14.1 |
| CUSTOMS_HOUSE | 26 | 42.3 | 23.5 | 14.5 |
| SMALL_WAREHOUSE | 129 | 31.8 | 20.4 | 9.0 |
| GUILD_HALL | 48 | 33.3 | 23.5 | 12.4 |
| HARBOR | 30 | 33.3 | 24.1 | 13.1 |
| FACTORY | 61 | 31.1 | 23.6 | 13.0 |
| RESIDENCE | 34 | 30.9 | 24.3 | 13.9 |
| LARGE_MARKET | 102 | 27.5 | 23.9 | 5.9 |
| LARGE_WAREHOUSE | 11 | 27.3 | 24.9 | 12.8 |
| TOBACCO_STORAGE | 227 | 25.6 | 23.7 | 8.2 |
| COFFEE_ROASTER | 160 | 25.6 | 24.4 | 10.1 |
| SMALL_MARKET | 160 | 25.3 | 24.7 | 1.4 |
| HACIENDA | 150 | 25.0 | 25.0 | 6.8 |
| LARGE_INDIGO_PLANT | 156 | 24.4 | 25.6 | 6.2 |
| SMALL_INDIGO_PLANT | 311 | 24.9 | 27.8 | 3.5 |
| SMALL_SUGAR_MILL | 160 | 23.4 | 26.6 | 5.0 |
| HOSPICE | 132 | 22.3 | 26.9 | 11.6 |
| LARGE_SUGAR_MILL | 159 | 21.4 | 28.6 | 5.5 |
| CONSTRUCTION_HUT | 133 | 19.2 | 29.1 | 9.7 |
| OFFICE | 44 | 14.8 | 26.6 | 14.5 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 152 | 25.3 |
| SMALL_INDIGO_PLANT | 78 | 26.3 |
| LARGE_SUGAR_MILL | 39 | 21.8 |
| SMALL_SUGAR_MILL | 14 | 35.7 |
| LARGE_MARKET | 11 | 22.7 |
| LARGE_INDIGO_PLANT | 11 | 9.1 |
| TOBACCO_STORAGE | 9 | 33.3 |
| HACIENDA | 6 | 16.7 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 71 | 33.1 |
| COFFEE | 66 | 14.4 |
| CORN | 60 | 26.7 |
| SUGAR | 57 | 24.6 |
| TOBACCO | 50 | 28.0 |
| INDIGO | 16 | 18.8 |

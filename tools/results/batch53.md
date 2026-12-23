# Self-play results: 80 games, 4 players

- average length: 15.6 rounds, 701 s per game
- game ended by: end of workers 64, end of export points 14, end of building spaces 2
- average winning score: 40.9
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v50 | 80 | 16.0 | 34.5 |
| v51 | 80 | 30.4 | 36.4 |
| v53 | 80 | 31.7 | 36.9 |
| v54 | 80 | 21.9 | 35.9 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 20.4 | 35.1 |
| 1 | 18.1 | 35.1 |
| 2 | 29.8 | 36.4 |
| 3 | 31.7 | 37.0 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 40.98 | 33.88 |
| VP from shipping | 21.29 | 19.97 |
| VP from buildings | 15.73 | 13.07 |
| large building bonus VP | 3.96 | 0.83 |
| doubloons left | 2.08 | 2.34 |
| buildings | 7.82 | 7.12 |
| large buildings | 0.64 | 0.16 |
| plantations | 8.73 | 8.86 |
| quarries | 0.48 | 0.35 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 65 | 46.9 | 37.2 |
| balanced | 101 | 20.8 | 34.8 |
| shipper (>60% shipping) | 154 | 18.5 | 36.1 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 240 | 16.0 |
| 1 | 65 | 47.9 |
| 2 | 14 | 67.9 |
| 3+ | 1 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.77 / 0.94 | 0.86 / 0.97 | 0.86 / 0.94 | 2.49 / 2.86 |
| CAPTAIN | 0.67 / 0.61 | 1.00 / 1.16 | 0.91 / 1.08 | 2.59 / 2.85 |
| CRAFTSMAN | 0.71 / 0.82 | 0.89 / 0.86 | 0.54 / 0.42 | 2.14 / 2.10 |
| MAYOR | 1.10 / 0.78 | 1.04 / 0.82 | 0.82 / 0.61 | 2.96 / 2.21 |
| PROSPECTOR | 0.60 / 0.78 | 0.78 / 0.71 | 0.40 / 0.29 | 1.78 / 1.79 |
| SETTLER | 0.63 / 0.63 | 0.45 / 0.72 | 0.43 / 0.48 | 1.51 / 1.83 |
| TRADER | 0.52 / 0.45 | 0.98 / 0.75 | 0.71 / 0.68 | 2.21 / 1.88 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| TRADER | 11 | 39.4 |
| MAYOR | 68 | 36.5 |
| SETTLER | 62 | 29.0 |
| CRAFTSMAN | 53 | 25.5 |
| CAPTAIN | 16 | 18.8 |
| PROSPECTOR | 54 | 15.4 |
| BUILDER | 56 | 14.3 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| FORTRESS | 32 | 63.5 | 20.7 | 12.9 |
| GUILD_HALL | 44 | 54.5 | 20.3 | 11.9 |
| RESIDENCE | 7 | 57.1 | 24.3 | 13.9 |
| CITY_HALL | 8 | 50.0 | 24.4 | 14.4 |
| WHARF | 37 | 35.1 | 23.7 | 12.8 |
| COFFEE_ROASTER | 172 | 30.1 | 19.0 | 8.8 |
| OFFICE | 69 | 31.6 | 23.2 | 14.4 |
| SMALL_INDIGO_PLANT | 317 | 25.1 | 16.7 | 2.6 |
| LARGE_MARKET | 100 | 29.0 | 23.2 | 4.8 |
| FACTORY | 70 | 29.3 | 23.8 | 12.3 |
| SMALL_MARKET | 160 | 27.0 | 23.0 | 1.3 |
| TOBACCO_STORAGE | 238 | 25.7 | 23.0 | 8.1 |
| HARBOR | 44 | 26.1 | 24.8 | 13.8 |
| SMALL_WAREHOUSE | 154 | 24.8 | 25.2 | 9.4 |
| HOSPICE | 153 | 24.7 | 25.2 | 11.4 |
| HACIENDA | 155 | 24.6 | 25.4 | 6.7 |
| SMALL_SUGAR_MILL | 159 | 24.4 | 25.6 | 4.0 |
| CONSTRUCTION_HUT | 73 | 22.4 | 25.8 | 7.5 |
| LARGE_INDIGO_PLANT | 160 | 22.4 | 27.6 | 6.2 |
| CUSTOMS_HOUSE | 5 | 16.7 | 25.1 | 13.8 |
| LARGE_WAREHOUSE | 19 | 15.8 | 25.6 | 12.9 |
| LARGE_SUGAR_MILL | 160 | 19.8 | 30.2 | 5.5 |
| UNIVERSITY | 7 | 14.3 | 25.2 | 16.4 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 155 | 26.6 |
| SMALL_INDIGO_PLANT | 120 | 25.0 |
| LARGE_MARKET | 20 | 22.5 |
| LARGE_SUGAR_MILL | 13 | 17.9 |
| COFFEE_ROASTER | 5 | 10.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| COFFEE | 77 | 23.2 |
| QUARRY | 74 | 32.4 |
| CORN | 55 | 18.2 |
| TOBACCO | 48 | 24.0 |
| SUGAR | 44 | 18.6 |
| INDIGO | 22 | 38.6 |

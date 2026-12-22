# Self-play results: 50 games, 4 players

- average length: 15.6 rounds, 631 s per game
- game ended by: end of workers 40, end of export points 10
- average winning score: 39.9
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v1 | 100 | 19.0 | 34.5 |
| v8 | 100 | 31.0 | 35.5 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 21.0 | 34.7 |
| 1 | 17.0 | 33.4 |
| 2 | 35.0 | 36.6 |
| 3 | 27.0 | 35.3 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.78 | 33.17 |
| VP from shipping | 21.65 | 20.25 |
| VP from buildings | 13.98 | 11.86 |
| large building bonus VP | 4.15 | 1.06 |
| doubloons left | 3.95 | 3.43 |
| buildings | 7.02 | 6.72 |
| large buildings | 0.67 | 0.23 |
| plantations | 9.16 | 9.49 |
| quarries | 0.38 | 0.17 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 26 | 55.8 | 34.3 |
| balanced | 80 | 22.5 | 35.2 |
| shipper (>60% shipping) | 94 | 18.6 | 35.0 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 139 | 15.1 |
| 1 | 52 | 45.2 |
| 2 | 9 | 61.1 |
| 3+ | 0 | 0.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.93 / 0.94 | 0.67 / 0.94 | 0.69 / 0.67 | 2.29 / 2.56 |
| CAPTAIN | 0.60 / 0.61 | 1.24 / 1.00 | 0.93 / 0.84 | 2.76 / 2.45 |
| CRAFTSMAN | 0.73 / 0.86 | 0.69 / 0.86 | 0.73 / 0.59 | 2.15 / 2.30 |
| MAYOR | 0.91 / 0.77 | 1.04 / 0.81 | 0.55 / 0.70 | 2.49 / 2.28 |
| PROSPECTOR | 0.64 / 0.72 | 0.78 / 0.92 | 0.49 / 0.59 | 1.91 / 2.23 |
| SETTLER | 0.64 / 0.67 | 0.67 / 0.80 | 0.60 / 0.45 | 1.91 / 1.92 |
| TRADER | 0.56 / 0.43 | 0.91 / 0.68 | 0.64 / 0.78 | 2.11 / 1.88 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| MAYOR | 43 | 41.9 |
| CAPTAIN | 12 | 29.2 |
| CRAFTSMAN | 29 | 25.9 |
| TRADER | 2 | 25.0 |
| BUILDER | 36 | 22.2 |
| SETTLER | 35 | 18.6 |
| PROSPECTOR | 43 | 14.0 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| WHARF | 4 | 100.0 | 23.5 | 12.0 |
| FORTRESS | 20 | 60.0 | 21.1 | 12.6 |
| GUILD_HALL | 30 | 51.7 | 20.3 | 12.5 |
| SMALL_INDIGO_PLANT | 200 | 25.0 | 0.0 | 3.7 |
| CUSTOMS_HOUSE | 9 | 44.4 | 24.1 | 14.9 |
| TOBACCO_STORAGE | 146 | 30.5 | 10.2 | 8.0 |
| LARGE_MARKET | 52 | 38.5 | 20.3 | 12.6 |
| OFFICE | 8 | 37.5 | 24.5 | 15.5 |
| COFFEE_ROASTER | 116 | 29.7 | 18.5 | 10.6 |
| FACTORY | 18 | 33.3 | 24.2 | 13.8 |
| RESIDENCE | 9 | 33.3 | 24.6 | 14.4 |
| SMALL_WAREHOUSE | 88 | 28.4 | 22.3 | 8.8 |
| SMALL_MARKET | 100 | 28.0 | 22.0 | 1.9 |
| SMALL_SUGAR_MILL | 100 | 23.0 | 27.0 | 3.9 |
| HACIENDA | 94 | 20.2 | 29.2 | 7.1 |
| LARGE_INDIGO_PLANT | 100 | 18.5 | 31.5 | 1.3 |
| LARGE_WAREHOUSE | 8 | 12.5 | 25.5 | 14.2 |
| HOSPICE | 79 | 17.1 | 30.2 | 11.0 |
| LARGE_SUGAR_MILL | 98 | 17.3 | 32.4 | 5.7 |
| CONSTRUCTION_HUT | 78 | 14.1 | 32.0 | 9.2 |
| HARBOR | 2 | 0.0 | 25.3 | 12.5 |
| CITY_HALL | 2 | 0.0 | 25.3 | 16.0 |

## First building bought

| building | player-games | win % |
|---|---|---|
| LARGE_INDIGO_PLANT | 99 | 18.7 |
| SMALL_MARKET | 44 | 36.4 |
| SMALL_INDIGO_PLANT | 22 | 29.5 |
| LARGE_SUGAR_MILL | 22 | 9.1 |
| TOBACCO_STORAGE | 9 | 66.7 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| COFFEE | 52 | 21.2 |
| INDIGO | 40 | 21.2 |
| CORN | 34 | 26.5 |
| TOBACCO | 30 | 41.7 |
| SUGAR | 29 | 20.7 |
| QUARRY | 15 | 20.0 |

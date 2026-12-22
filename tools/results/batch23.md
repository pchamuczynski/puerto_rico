# Self-play results: 50 games, 4 players

- average length: 15.7 rounds, 783 s per game
- game ended by: end of workers 42, end of export points 6, end of building spaces 2
- average winning score: 39.3
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v15 | 50 | 20.0 | 34.1 |
| v16 | 50 | 27.0 | 34.8 |
| v19 | 50 | 25.0 | 34.3 |
| v20 | 50 | 28.0 | 34.3 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 30.0 | 34.0 |
| 1 | 17.0 | 33.6 |
| 2 | 41.0 | 36.0 |
| 3 | 12.0 | 33.9 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.07 | 32.46 |
| VP from shipping | 19.24 | 18.90 |
| VP from buildings | 15.69 | 12.51 |
| large building bonus VP | 4.14 | 1.05 |
| doubloons left | 2.83 | 2.87 |
| buildings | 7.97 | 6.93 |
| large buildings | 0.78 | 0.23 |
| plantations | 9.41 | 9.02 |
| quarries | 0.50 | 0.33 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 44 | 40.9 | 35.1 |
| balanced | 68 | 31.6 | 34.5 |
| shipper (>60% shipping) | 88 | 11.9 | 34.0 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 134 | 13.1 |
| 1 | 55 | 47.3 |
| 2 | 10 | 65.0 |
| 3+ | 1 | 0.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.88 / 0.94 | 0.83 / 0.88 | 0.93 / 0.68 | 2.64 / 2.49 |
| CAPTAIN | 0.64 / 0.57 | 0.93 / 1.00 | 0.84 / 0.92 | 2.41 / 2.49 |
| CRAFTSMAN | 0.69 / 0.86 | 0.67 / 0.92 | 0.64 / 0.56 | 2.00 / 2.35 |
| MAYOR | 0.83 / 0.73 | 1.19 / 0.77 | 0.57 / 0.61 | 2.59 / 2.11 |
| PROSPECTOR | 0.71 / 0.81 | 0.86 / 0.86 | 0.47 / 0.63 | 2.03 / 2.30 |
| SETTLER | 0.72 / 0.55 | 0.64 / 0.74 | 0.47 / 0.55 | 1.83 / 1.84 |
| TRADER | 0.53 / 0.55 | 0.88 / 0.82 | 0.83 / 0.68 | 2.24 / 2.05 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 29 | 51.7 |
| MAYOR | 24 | 29.2 |
| TRADER | 15 | 23.3 |
| PROSPECTOR | 50 | 23.0 |
| BUILDER | 47 | 20.2 |
| CRAFTSMAN | 21 | 14.3 |
| CAPTAIN | 14 | 3.6 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CUSTOMS_HOUSE | 5 | 60.0 | 24.1 | 14.8 |
| GUILD_HALL | 30 | 55.0 | 19.7 | 13.1 |
| FORTRESS | 28 | 51.8 | 20.6 | 13.0 |
| HARBOR | 12 | 37.5 | 24.2 | 14.7 |
| SMALL_MARKET | 100 | 31.5 | 18.5 | 1.1 |
| COFFEE_ROASTER | 115 | 30.4 | 17.6 | 10.5 |
| WHARF | 14 | 35.7 | 24.2 | 14.0 |
| CITY_HALL | 7 | 35.7 | 24.6 | 14.7 |
| HACIENDA | 96 | 30.7 | 19.7 | 6.5 |
| FACTORY | 27 | 33.3 | 23.7 | 14.0 |
| RESIDENCE | 8 | 31.2 | 24.7 | 13.9 |
| OFFICE | 27 | 29.6 | 24.3 | 15.9 |
| CONSTRUCTION_HUT | 89 | 27.5 | 23.0 | 9.8 |
| SMALL_WAREHOUSE | 92 | 27.2 | 23.1 | 7.6 |
| TOBACCO_STORAGE | 145 | 25.5 | 23.6 | 8.1 |
| HOSPICE | 93 | 24.7 | 25.2 | 11.2 |
| LARGE_MARKET | 54 | 24.1 | 25.3 | 9.5 |
| SMALL_SUGAR_MILL | 100 | 22.5 | 27.5 | 3.7 |
| LARGE_SUGAR_MILL | 100 | 22.5 | 27.5 | 6.5 |
| LARGE_INDIGO_PLANT | 100 | 19.5 | 30.5 | 1.3 |
| UNIVERSITY | 1 | 0.0 | 25.1 | 15.0 |
| SMALL_INDIGO_PLANT | 199 | 24.9 | 50.0 | 3.7 |
| LARGE_WAREHOUSE | 4 | 0.0 | 25.5 | 11.8 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 100 | 31.5 |
| LARGE_INDIGO_PLANT | 91 | 19.8 |
| LARGE_SUGAR_MILL | 9 | 5.6 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 45 | 46.7 |
| INDIGO | 43 | 18.6 |
| CORN | 39 | 15.4 |
| TOBACCO | 32 | 18.8 |
| COFFEE | 26 | 19.2 |
| SUGAR | 15 | 26.7 |

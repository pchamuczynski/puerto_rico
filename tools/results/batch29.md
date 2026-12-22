# Self-play results: 50 games, 4 players

- average length: 15.7 rounds, 830 s per game
- game ended by: end of workers 41, end of export points 6, end of building spaces 3
- average winning score: 39.8
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v16 | 50 | 16.3 | 33.7 |
| v21 | 50 | 29.7 | 34.9 |
| v25 | 50 | 23.7 | 36.1 |
| v27 | 50 | 30.3 | 36.1 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 19.7 | 34.8 |
| 1 | 24.3 | 34.6 |
| 2 | 26.3 | 35.7 |
| 3 | 29.7 | 35.5 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 38.88 | 33.61 |
| VP from shipping | 19.37 | 18.67 |
| VP from buildings | 15.36 | 13.48 |
| large building bonus VP | 4.15 | 1.46 |
| doubloons left | 2.83 | 3.09 |
| buildings | 7.58 | 7.28 |
| large buildings | 0.73 | 0.32 |
| plantations | 8.97 | 8.91 |
| quarries | 0.42 | 0.47 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 57 | 37.1 | 36.7 |
| balanced | 77 | 18.4 | 33.8 |
| shipper (>60% shipping) | 66 | 22.2 | 35.5 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 128 | 16.3 |
| 1 | 58 | 38.5 |
| 2 | 12 | 40.3 |
| 3+ | 2 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.95 / 0.87 | 1.14 / 0.89 | 0.64 / 0.78 | 2.73 / 2.54 |
| CAPTAIN | 0.54 / 0.57 | 1.00 / 1.03 | 1.02 / 0.88 | 2.56 / 2.48 |
| CRAFTSMAN | 0.86 / 0.68 | 0.75 / 0.95 | 0.61 / 0.53 | 2.22 / 2.16 |
| MAYOR | 0.90 / 0.83 | 0.86 / 0.82 | 0.64 / 0.63 | 2.41 / 2.28 |
| PROSPECTOR | 0.75 / 0.79 | 0.73 / 0.78 | 0.42 / 0.58 | 1.90 / 2.16 |
| SETTLER | 0.58 / 0.73 | 0.56 / 0.71 | 0.49 / 0.53 | 1.63 / 1.97 |
| TRADER | 0.42 / 0.53 | 0.97 / 0.82 | 0.86 / 0.77 | 2.25 / 2.12 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| CRAFTSMAN | 26 | 51.9 |
| MAYOR | 44 | 24.2 |
| CAPTAIN | 10 | 23.3 |
| BUILDER | 45 | 23.3 |
| SETTLER | 36 | 20.4 |
| PROSPECTOR | 35 | 16.2 |
| TRADER | 4 | 0.0 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CITY_HALL | 7 | 57.1 | 23.8 | 14.7 |
| GUILD_HALL | 33 | 46.5 | 20.8 | 12.3 |
| SMALL_INDIGO_PLANT | 200 | 25.0 | 0.0 | 3.1 |
| RESIDENCE | 14 | 45.2 | 23.5 | 14.2 |
| CUSTOMS_HOUSE | 7 | 42.9 | 24.4 | 15.0 |
| WHARF | 16 | 38.5 | 23.8 | 14.2 |
| FORTRESS | 27 | 34.6 | 23.5 | 13.4 |
| LARGE_MARKET | 63 | 32.0 | 21.8 | 6.0 |
| FACTORY | 47 | 32.3 | 22.8 | 12.7 |
| LARGE_WAREHOUSE | 6 | 33.3 | 24.7 | 13.0 |
| UNIVERSITY | 3 | 33.3 | 24.9 | 17.0 |
| COFFEE_ROASTER | 116 | 27.6 | 21.4 | 10.0 |
| LARGE_INDIGO_PLANT | 100 | 26.0 | 24.0 | 4.0 |
| SMALL_SUGAR_MILL | 100 | 25.0 | 25.0 | 4.4 |
| LARGE_SUGAR_MILL | 99 | 24.7 | 25.2 | 6.1 |
| SMALL_MARKET | 100 | 24.7 | 25.3 | 1.1 |
| TOBACCO_STORAGE | 143 | 24.6 | 26.0 | 8.4 |
| CONSTRUCTION_HUT | 72 | 21.5 | 27.0 | 10.0 |
| HACIENDA | 93 | 21.7 | 27.9 | 7.6 |
| OFFICE | 28 | 19.6 | 25.9 | 14.9 |
| HARBOR | 16 | 18.8 | 25.5 | 14.3 |
| HOSPICE | 90 | 20.6 | 28.6 | 11.2 |
| SMALL_WAREHOUSE | 94 | 20.2 | 29.2 | 8.8 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 100 | 24.7 |
| SMALL_INDIGO_PLANT | 52 | 29.8 |
| LARGE_INDIGO_PLANT | 28 | 18.5 |
| LARGE_SUGAR_MILL | 14 | 23.8 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 45 | 25.2 |
| CORN | 41 | 21.1 |
| INDIGO | 39 | 32.1 |
| TOBACCO | 31 | 30.1 |
| COFFEE | 27 | 16.0 |
| SUGAR | 17 | 22.5 |

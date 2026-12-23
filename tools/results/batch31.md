# Self-play results: 50 games, 4 players

- average length: 15.5 rounds, 812 s per game
- game ended by: end of workers 42, end of export points 6, end of building spaces 2
- average winning score: 39.7
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v16 | 100 | 23.5 | 34.6 |
| v29 | 100 | 26.5 | 34.9 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 28.0 | 33.8 |
| 1 | 29.0 | 35.2 |
| 2 | 21.0 | 34.5 |
| 3 | 22.0 | 35.3 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.57 | 32.62 |
| VP from shipping | 19.22 | 18.75 |
| VP from buildings | 15.78 | 12.66 |
| large building bonus VP | 4.57 | 1.21 |
| doubloons left | 2.23 | 2.41 |
| buildings | 7.90 | 7.03 |
| large buildings | 0.73 | 0.24 |
| plantations | 8.60 | 9.24 |
| quarries | 0.52 | 0.44 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 52 | 36.5 | 35.2 |
| balanced | 61 | 28.7 | 35.1 |
| shipper (>60% shipping) | 87 | 15.5 | 34.1 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 137 | 14.6 |
| 1 | 49 | 40.8 |
| 2 | 14 | 71.4 |
| 3+ | 0 | 0.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 1.07 / 0.97 | 1.10 / 0.84 | 0.67 / 0.76 | 2.83 / 2.57 |
| CAPTAIN | 0.53 / 0.66 | 0.90 / 1.12 | 1.02 / 0.86 | 2.45 / 2.64 |
| CRAFTSMAN | 0.60 / 0.72 | 0.82 / 0.83 | 0.43 / 0.59 | 1.85 / 2.14 |
| MAYOR | 0.80 / 0.79 | 0.87 / 0.83 | 0.77 / 0.56 | 2.43 / 2.18 |
| PROSPECTOR | 0.85 / 0.72 | 0.78 / 0.76 | 0.45 / 0.52 | 2.08 / 2.01 |
| SETTLER | 0.80 / 0.68 | 0.53 / 0.74 | 0.40 / 0.45 | 1.73 / 1.86 |
| TRADER | 0.35 / 0.46 | 1.00 / 0.88 | 0.82 / 0.68 | 2.17 / 2.02 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 32 | 35.9 |
| MAYOR | 36 | 27.8 |
| PROSPECTOR | 48 | 26.0 |
| TRADER | 4 | 25.0 |
| BUILDER | 43 | 20.9 |
| CRAFTSMAN | 18 | 19.4 |
| CAPTAIN | 19 | 13.2 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| LARGE_WAREHOUSE | 2 | 75.0 | 24.5 | 14.0 |
| GUILD_HALL | 31 | 66.1 | 17.5 | 12.4 |
| CITY_HALL | 9 | 61.1 | 23.3 | 14.1 |
| SMALL_INDIGO_PLANT | 199 | 25.1 | 0.0 | 2.9 |
| FORTRESS | 25 | 44.0 | 22.3 | 13.4 |
| COFFEE_ROASTER | 108 | 34.7 | 13.6 | 10.0 |
| WHARF | 16 | 37.5 | 23.9 | 14.0 |
| SMALL_WAREHOUSE | 92 | 29.9 | 20.8 | 8.3 |
| CUSTOMS_HOUSE | 6 | 33.3 | 24.7 | 14.3 |
| TOBACCO_STORAGE | 146 | 27.1 | 19.4 | 8.5 |
| SMALL_MARKET | 100 | 28.0 | 22.0 | 1.1 |
| HOSPICE | 91 | 27.5 | 22.9 | 11.0 |
| LARGE_MARKET | 51 | 26.5 | 24.5 | 6.9 |
| LARGE_INDIGO_PLANT | 100 | 25.0 | 25.0 | 3.1 |
| SMALL_SUGAR_MILL | 100 | 24.5 | 25.5 | 3.3 |
| HARBOR | 21 | 23.8 | 25.1 | 13.9 |
| FACTORY | 34 | 22.1 | 25.6 | 13.2 |
| LARGE_SUGAR_MILL | 100 | 22.5 | 27.5 | 5.9 |
| OFFICE | 34 | 19.1 | 26.2 | 14.6 |
| HACIENDA | 97 | 21.1 | 28.6 | 5.7 |
| RESIDENCE | 6 | 16.7 | 25.3 | 14.3 |
| CONSTRUCTION_HUT | 89 | 20.2 | 28.8 | 9.1 |
| UNIVERSITY | 1 | 0.0 | 25.1 | 15.0 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 99 | 27.3 |
| LARGE_INDIGO_PLANT | 43 | 24.4 |
| SMALL_INDIGO_PLANT | 43 | 24.4 |
| LARGE_MARKET | 6 | 16.7 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 44 | 25.0 |
| QUARRY | 44 | 34.1 |
| INDIGO | 35 | 24.3 |
| COFFEE | 34 | 11.8 |
| SUGAR | 23 | 32.6 |
| TOBACCO | 20 | 20.0 |

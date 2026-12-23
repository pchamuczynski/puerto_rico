# Self-play results: 50 games, 4 players

- average length: 15.4 rounds, 704 s per game
- game ended by: end of workers 41, end of export points 7, end of building spaces 2
- average winning score: 39.2
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v16 | 100 | 17.0 | 33.6 |
| v29 | 100 | 33.0 | 35.3 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 16.0 | 33.8 |
| 1 | 24.0 | 34.4 |
| 2 | 30.0 | 35.2 |
| 3 | 30.0 | 34.4 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 38.77 | 32.77 |
| VP from shipping | 20.23 | 18.92 |
| VP from buildings | 14.52 | 12.71 |
| large building bonus VP | 4.02 | 1.15 |
| doubloons left | 2.32 | 2.58 |
| buildings | 7.41 | 7.07 |
| large buildings | 0.70 | 0.26 |
| plantations | 8.73 | 8.97 |
| quarries | 0.39 | 0.36 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 47 | 42.6 | 36.1 |
| balanced | 60 | 17.5 | 32.7 |
| shipper (>60% shipping) | 93 | 21.0 | 34.7 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 141 | 17.7 |
| 1 | 42 | 32.1 |
| 2 | 17 | 67.6 |
| 3+ | 0 | 0.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.95 / 0.99 | 0.80 / 0.95 | 0.95 / 0.70 | 2.70 / 2.65 |
| CAPTAIN | 0.62 / 0.62 | 0.96 / 1.03 | 0.91 / 0.90 | 2.50 / 2.55 |
| CRAFTSMAN | 0.77 / 0.75 | 1.00 / 0.82 | 0.29 / 0.56 | 2.05 / 2.13 |
| MAYOR | 0.80 / 0.88 | 0.98 / 0.79 | 0.61 / 0.62 | 2.39 / 2.30 |
| PROSPECTOR | 0.75 / 0.74 | 0.71 / 0.83 | 0.46 / 0.51 | 1.93 / 2.09 |
| SETTLER | 0.66 / 0.59 | 0.68 / 0.68 | 0.41 / 0.44 | 1.75 / 1.71 |
| TRADER | 0.45 / 0.42 | 0.86 / 0.89 | 0.79 / 0.60 | 2.09 / 1.92 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 29 | 39.7 |
| CRAFTSMAN | 29 | 36.2 |
| MAYOR | 39 | 26.9 |
| CAPTAIN | 15 | 20.0 |
| PROSPECTOR | 42 | 19.0 |
| BUILDER | 46 | 14.1 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CUSTOMS_HOUSE | 5 | 60.0 | 24.1 | 15.4 |
| GUILD_HALL | 28 | 55.4 | 20.1 | 12.1 |
| RESIDENCE | 9 | 55.6 | 23.6 | 14.1 |
| CITY_HALL | 8 | 50.0 | 24.0 | 15.1 |
| UNIVERSITY | 2 | 50.0 | 24.7 | 16.0 |
| FORTRESS | 26 | 34.6 | 23.6 | 12.8 |
| LARGE_WAREHOUSE | 6 | 33.3 | 24.7 | 12.8 |
| WHARF | 17 | 32.4 | 24.3 | 13.8 |
| SMALL_SUGAR_MILL | 100 | 29.0 | 21.0 | 3.5 |
| FACTORY | 27 | 31.5 | 24.0 | 13.0 |
| SMALL_WAREHOUSE | 97 | 28.4 | 21.8 | 7.3 |
| LARGE_INDIGO_PLANT | 100 | 27.0 | 23.0 | 2.7 |
| COFFEE_ROASTER | 108 | 26.4 | 23.4 | 9.8 |
| SMALL_MARKET | 100 | 24.5 | 25.5 | 1.1 |
| HOSPICE | 92 | 24.5 | 25.5 | 11.3 |
| LARGE_MARKET | 48 | 24.0 | 25.3 | 7.5 |
| TOBACCO_STORAGE | 142 | 24.3 | 26.7 | 9.1 |
| LARGE_SUGAR_MILL | 99 | 23.2 | 26.7 | 6.0 |
| OFFICE | 23 | 21.7 | 25.4 | 14.8 |
| HACIENDA | 99 | 22.2 | 27.7 | 5.8 |
| HARBOR | 11 | 18.2 | 25.4 | 12.7 |
| CONSTRUCTION_HUT | 88 | 18.2 | 30.4 | 8.8 |
| SMALL_INDIGO_PLANT | 198 | 24.2 | 100.0 | 2.9 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 100 | 24.5 |
| SMALL_INDIGO_PLANT | 49 | 28.6 |
| LARGE_INDIGO_PLANT | 45 | 22.2 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 47 | 14.9 |
| QUARRY | 45 | 35.6 |
| INDIGO | 45 | 24.4 |
| COFFEE | 27 | 24.1 |
| SUGAR | 19 | 31.6 |
| TOBACCO | 17 | 20.6 |

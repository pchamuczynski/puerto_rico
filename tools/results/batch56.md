# Self-play results: 80 games, 4 players

- average length: 15.2 rounds, 651 s per game
- game ended by: end of workers 59, end of export points 15, end of building spaces 6
- average winning score: 41.4
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v51 | 80 | 18.8 | 35.7 |
| v57 | 80 | 22.5 | 36.9 |
| v59 | 80 | 27.5 | 37.0 |
| v60 | 80 | 31.2 | 37.5 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 20.6 | 36.4 |
| 1 | 25.0 | 36.4 |
| 2 | 24.4 | 37.2 |
| 3 | 30.0 | 37.1 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 41.35 | 35.06 |
| VP from shipping | 20.64 | 20.62 |
| VP from buildings | 16.11 | 13.03 |
| large building bonus VP | 4.60 | 1.41 |
| doubloons left | 2.40 | 2.35 |
| buildings | 7.86 | 7.02 |
| large buildings | 0.76 | 0.28 |
| plantations | 8.56 | 8.83 |
| quarries | 0.61 | 0.38 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 79 | 41.1 | 38.4 |
| balanced | 90 | 24.4 | 36.9 |
| shipper (>60% shipping) | 151 | 16.9 | 35.9 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 213 | 15.5 |
| 1 | 83 | 39.8 |
| 2 | 23 | 56.5 |
| 3+ | 1 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.88 / 0.89 | 1.09 / 0.89 | 0.65 / 0.78 | 2.61 / 2.55 |
| CAPTAIN | 0.61 / 0.58 | 0.95 / 1.18 | 0.76 / 1.05 | 2.33 / 2.81 |
| CRAFTSMAN | 0.83 / 0.77 | 0.76 / 0.88 | 0.47 / 0.50 | 2.06 / 2.15 |
| MAYOR | 0.81 / 0.87 | 0.95 / 0.93 | 0.82 / 0.54 | 2.58 / 2.34 |
| PROSPECTOR | 0.48 / 0.81 | 0.85 / 0.64 | 0.33 / 0.29 | 1.66 / 1.74 |
| SETTLER | 0.81 / 0.65 | 0.55 / 0.69 | 0.41 / 0.41 | 1.76 / 1.75 |
| TRADER | 0.59 / 0.44 | 0.84 / 0.80 | 0.75 / 0.58 | 2.18 / 1.82 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| CAPTAIN | 13 | 46.2 |
| SETTLER | 63 | 34.1 |
| CRAFTSMAN | 59 | 28.8 |
| TRADER | 4 | 25.0 |
| MAYOR | 72 | 23.6 |
| BUILDER | 61 | 22.1 |
| PROSPECTOR | 48 | 8.3 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| GUILD_HALL | 50 | 59.0 | 18.7 | 12.1 |
| SMALL_INDIGO_PLANT | 320 | 25.0 | 0.0 | 2.5 |
| RESIDENCE | 15 | 46.7 | 23.9 | 13.5 |
| LARGE_WAREHOUSE | 20 | 45.0 | 23.7 | 12.7 |
| FORTRESS | 39 | 43.6 | 22.4 | 12.7 |
| COFFEE_ROASTER | 172 | 32.6 | 16.2 | 8.9 |
| CITY_HALL | 15 | 40.0 | 24.3 | 13.7 |
| LARGE_MARKET | 96 | 33.3 | 21.4 | 4.8 |
| FACTORY | 65 | 33.1 | 22.9 | 12.1 |
| SMALL_WAREHOUSE | 151 | 29.5 | 21.0 | 8.9 |
| OFFICE | 47 | 30.9 | 24.0 | 14.0 |
| HARBOR | 36 | 30.6 | 24.3 | 13.2 |
| WHARF | 32 | 29.7 | 24.5 | 12.7 |
| UNIVERSITY | 10 | 30.0 | 24.8 | 15.5 |
| HOSPICE | 144 | 26.7 | 23.6 | 10.9 |
| LARGE_INDIGO_PLANT | 160 | 25.6 | 24.4 | 6.5 |
| SMALL_MARKET | 160 | 24.4 | 25.6 | 1.2 |
| HACIENDA | 152 | 24.3 | 25.6 | 6.4 |
| TOBACCO_STORAGE | 234 | 23.9 | 27.9 | 8.0 |
| CUSTOMS_HOUSE | 13 | 19.2 | 25.2 | 14.7 |
| SMALL_SUGAR_MILL | 159 | 21.7 | 28.3 | 4.3 |
| LARGE_SUGAR_MILL | 158 | 21.2 | 28.7 | 5.7 |
| CONSTRUCTION_HUT | 73 | 14.4 | 28.1 | 6.6 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 159 | 24.5 |
| SMALL_INDIGO_PLANT | 126 | 26.6 |
| LARGE_MARKET | 12 | 41.7 |
| LARGE_SUGAR_MILL | 10 | 0.0 |
| TOBACCO_STORAGE | 5 | 0.0 |
| SMALL_SUGAR_MILL | 5 | 50.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 76 | 36.8 |
| COFFEE | 64 | 25.8 |
| TOBACCO | 52 | 21.2 |
| CORN | 51 | 13.7 |
| SUGAR | 51 | 22.5 |
| INDIGO | 26 | 23.1 |

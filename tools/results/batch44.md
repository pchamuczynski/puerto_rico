# Self-play results: 80 games, 4 players

- average length: 15.8 rounds, 771 s per game
- game ended by: end of workers 68, end of export points 9, end of building spaces 3
- average winning score: 38.5
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 80 | 34.8 | 34.7 |
| v34 | 80 | 23.5 | 33.4 |
| v35 | 80 | 22.5 | 33.4 |
| v36 | 80 | 19.2 | 33.5 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 18.5 | 32.9 |
| 1 | 30.6 | 33.5 |
| 2 | 25.4 | 34.1 |
| 3 | 25.4 | 34.3 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 37.84 | 32.04 |
| VP from shipping | 18.53 | 18.51 |
| VP from buildings | 15.43 | 12.35 |
| large building bonus VP | 3.88 | 1.18 |
| doubloons left | 2.35 | 1.91 |
| buildings | 7.61 | 6.78 |
| large buildings | 0.73 | 0.24 |
| plantations | 9.25 | 9.52 |
| quarries | 0.58 | 0.41 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 78 | 42.3 | 34.6 |
| balanced | 111 | 29.1 | 32.9 |
| shipper (>60% shipping) | 131 | 11.2 | 33.9 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 221 | 14.6 |
| 1 | 77 | 41.3 |
| 2 | 21 | 71.4 |
| 3+ | 1 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.77 / 0.95 | 0.91 / 0.96 | 0.69 / 0.88 | 2.38 / 2.79 |
| CAPTAIN | 0.47 / 0.65 | 1.10 / 1.02 | 0.92 / 1.10 | 2.49 / 2.76 |
| CRAFTSMAN | 0.69 / 0.82 | 0.66 / 0.88 | 0.44 / 0.48 | 1.78 / 2.18 |
| MAYOR | 0.94 / 0.73 | 0.89 / 0.81 | 0.92 / 0.65 | 2.75 / 2.19 |
| PROSPECTOR | 0.81 / 0.70 | 0.87 / 0.79 | 0.53 / 0.37 | 2.20 / 1.86 |
| SETTLER | 0.74 / 0.67 | 0.66 / 0.72 | 0.47 / 0.66 | 1.87 / 2.05 |
| TRADER | 0.58 / 0.48 | 0.91 / 0.82 | 0.90 / 0.69 | 2.40 / 1.99 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 59 | 35.6 |
| MAYOR | 60 | 33.3 |
| PROSPECTOR | 64 | 25.5 |
| BUILDER | 57 | 20.8 |
| CRAFTSMAN | 42 | 16.3 |
| CAPTAIN | 24 | 12.5 |
| TRADER | 14 | 7.1 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CITY_HALL | 12 | 75.0 | 23.1 | 15.2 |
| GUILD_HALL | 42 | 63.1 | 19.2 | 12.8 |
| FORTRESS | 42 | 46.0 | 21.8 | 13.3 |
| RESIDENCE | 14 | 42.9 | 24.2 | 14.9 |
| FACTORY | 72 | 38.7 | 21.0 | 13.5 |
| HARBOR | 32 | 39.1 | 23.4 | 13.0 |
| TOBACCO_STORAGE | 233 | 29.2 | 13.8 | 8.1 |
| WHARF | 21 | 33.3 | 24.4 | 13.6 |
| CUSTOMS_HOUSE | 12 | 33.3 | 24.7 | 15.6 |
| SMALL_MARKET | 160 | 28.6 | 21.4 | 1.3 |
| OFFICE | 72 | 28.9 | 23.9 | 14.1 |
| COFFEE_ROASTER | 143 | 26.9 | 23.4 | 9.6 |
| LARGE_MARKET | 81 | 27.0 | 24.3 | 4.7 |
| SMALL_WAREHOUSE | 151 | 26.4 | 23.8 | 9.0 |
| CONSTRUCTION_HUT | 55 | 24.2 | 25.2 | 7.3 |
| HACIENDA | 156 | 23.9 | 26.0 | 6.8 |
| HOSPICE | 133 | 23.6 | 26.0 | 11.5 |
| LARGE_INDIGO_PLANT | 160 | 23.0 | 27.0 | 6.1 |
| LARGE_WAREHOUSE | 16 | 18.8 | 25.3 | 13.4 |
| SMALL_SUGAR_MILL | 159 | 21.6 | 28.4 | 4.2 |
| LARGE_SUGAR_MILL | 160 | 21.0 | 29.0 | 4.9 |
| UNIVERSITY | 1 | 0.0 | 25.1 | 16.0 |
| SMALL_INDIGO_PLANT | 319 | 24.8 | 100.0 | 3.0 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 159 | 28.2 |
| SMALL_INDIGO_PLANT | 115 | 21.4 |
| LARGE_SUGAR_MILL | 23 | 23.9 |
| LARGE_MARKET | 14 | 21.4 |
| COFFEE_ROASTER | 5 | 20.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 71 | 36.6 |
| CORN | 66 | 21.7 |
| COFFEE | 53 | 20.8 |
| TOBACCO | 48 | 21.9 |
| SUGAR | 43 | 22.5 |
| INDIGO | 39 | 21.8 |

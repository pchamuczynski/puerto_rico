# Self-play results: 80 games, 4 players

- average length: 15.5 rounds, 931 s per game
- game ended by: end of workers 71, end of export points 5, end of building spaces 4
- average winning score: 37.5
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 80 | 22.9 | 32.2 |
| v40 | 80 | 27.3 | 32.5 |
| v41 | 80 | 13.8 | 31.1 |
| v42 | 80 | 36.0 | 33.1 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 17.3 | 31.6 |
| 1 | 25.4 | 31.9 |
| 2 | 26.9 | 32.7 |
| 3 | 30.4 | 32.8 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 37.02 | 30.46 |
| VP from shipping | 18.59 | 16.54 |
| VP from buildings | 14.84 | 12.79 |
| large building bonus VP | 3.60 | 1.14 |
| doubloons left | 1.94 | 2.63 |
| buildings | 7.48 | 6.92 |
| large buildings | 0.62 | 0.24 |
| plantations | 9.05 | 9.31 |
| quarries | 0.53 | 0.45 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 94 | 34.9 | 32.7 |
| balanced | 116 | 22.3 | 31.6 |
| shipper (>60% shipping) | 110 | 19.4 | 32.6 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 228 | 16.7 |
| 1 | 74 | 43.2 |
| 2 | 17 | 52.9 |
| 3+ | 1 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.83 / 0.88 | 0.95 / 0.97 | 0.68 / 0.80 | 2.46 / 2.65 |
| CAPTAIN | 0.69 / 0.59 | 0.83 / 0.96 | 1.03 / 0.86 | 2.55 / 2.41 |
| CRAFTSMAN | 0.77 / 0.75 | 0.72 / 0.84 | 0.56 / 0.38 | 2.06 / 1.97 |
| MAYOR | 0.76 / 0.85 | 1.10 / 0.85 | 0.71 / 0.66 | 2.57 / 2.35 |
| PROSPECTOR | 0.75 / 0.75 | 0.83 / 0.81 | 0.33 / 0.40 | 1.91 / 1.95 |
| SETTLER | 0.74 / 0.65 | 0.70 / 0.73 | 0.45 / 0.64 | 1.89 / 2.02 |
| TRADER | 0.47 / 0.53 | 0.86 / 0.86 | 0.74 / 0.74 | 2.07 / 2.13 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 61 | 33.6 |
| CRAFTSMAN | 44 | 29.5 |
| CAPTAIN | 28 | 28.6 |
| BUILDER | 57 | 25.1 |
| PROSPECTOR | 63 | 19.8 |
| MAYOR | 58 | 19.5 |
| TRADER | 9 | 3.7 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CUSTOMS_HOUSE | 9 | 55.6 | 24.1 | 15.6 |
| FORTRESS | 35 | 52.9 | 21.6 | 13.2 |
| GUILD_HALL | 43 | 48.8 | 21.3 | 12.3 |
| UNIVERSITY | 3 | 50.0 | 24.8 | 15.3 |
| CITY_HALL | 13 | 42.3 | 24.3 | 14.0 |
| TOBACCO_STORAGE | 237 | 28.3 | 15.5 | 8.1 |
| HARBOR | 37 | 33.3 | 23.9 | 13.8 |
| CONSTRUCTION_HUT | 70 | 31.7 | 23.1 | 7.5 |
| SMALL_WAREHOUSE | 147 | 29.4 | 21.3 | 9.1 |
| LARGE_MARKET | 93 | 29.0 | 23.3 | 4.6 |
| FACTORY | 72 | 28.9 | 23.9 | 12.9 |
| COFFEE_ROASTER | 153 | 26.9 | 23.3 | 9.1 |
| RESIDENCE | 11 | 27.3 | 24.9 | 14.3 |
| WHARF | 27 | 25.9 | 24.9 | 13.1 |
| HOSPICE | 146 | 25.2 | 24.8 | 11.4 |
| SMALL_SUGAR_MILL | 160 | 24.5 | 25.5 | 4.7 |
| SMALL_MARKET | 160 | 24.2 | 25.8 | 1.3 |
| LARGE_SUGAR_MILL | 159 | 21.9 | 28.1 | 5.3 |
| HACIENDA | 153 | 21.1 | 28.5 | 7.2 |
| LARGE_INDIGO_PLANT | 160 | 21.0 | 29.0 | 6.1 |
| OFFICE | 55 | 14.2 | 27.2 | 14.7 |
| LARGE_WAREHOUSE | 2 | 0.0 | 25.2 | 11.5 |
| SMALL_INDIGO_PLANT | 319 | 24.8 | 100.0 | 2.9 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 158 | 24.5 |
| SMALL_INDIGO_PLANT | 117 | 23.4 |
| LARGE_MARKET | 22 | 40.9 |
| LARGE_SUGAR_MILL | 15 | 13.3 |
| TOBACCO_STORAGE | 6 | 50.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 74 | 21.4 |
| QUARRY | 71 | 34.5 |
| COFFEE | 54 | 22.2 |
| TOBACCO | 51 | 21.6 |
| INDIGO | 38 | 28.9 |
| SUGAR | 32 | 17.7 |

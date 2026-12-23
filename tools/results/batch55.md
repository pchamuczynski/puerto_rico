# Self-play results: 80 games, 4 players

- average length: 15.2 rounds, 636 s per game
- game ended by: end of workers 62, end of export points 14, end of building spaces 4
- average winning score: 39.7
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v51 | 80 | 24.0 | 35.1 |
| v53 | 80 | 23.5 | 34.4 |
| v57 | 80 | 33.5 | 36.0 |
| v58 | 80 | 19.0 | 35.1 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 17.9 | 33.8 |
| 1 | 25.2 | 35.4 |
| 2 | 34.2 | 36.1 |
| 3 | 22.7 | 35.3 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.04 | 33.54 |
| VP from shipping | 18.82 | 19.21 |
| VP from buildings | 15.73 | 13.01 |
| large building bonus VP | 4.49 | 1.31 |
| doubloons left | 2.15 | 2.15 |
| buildings | 7.67 | 6.98 |
| large buildings | 0.79 | 0.28 |
| plantations | 8.74 | 9.15 |
| quarries | 0.43 | 0.36 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 98 | 40.8 | 36.1 |
| balanced | 84 | 24.2 | 34.4 |
| shipper (>60% shipping) | 138 | 14.3 | 35.0 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 205 | 13.7 |
| 1 | 94 | 39.2 |
| 2 | 20 | 75.0 |
| 3+ | 1 | 0.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.81 / 0.91 | 1.00 / 0.87 | 0.67 / 0.82 | 2.48 / 2.60 |
| CAPTAIN | 0.55 / 0.61 | 0.82 / 1.21 | 0.74 / 1.05 | 2.12 / 2.87 |
| CRAFTSMAN | 0.71 / 0.79 | 0.79 / 0.85 | 0.55 / 0.38 | 2.05 / 2.02 |
| MAYOR | 0.94 / 0.88 | 0.94 / 0.90 | 0.68 / 0.56 | 2.55 / 2.34 |
| PROSPECTOR | 0.69 / 0.72 | 0.74 / 0.69 | 0.33 / 0.30 | 1.77 / 1.72 |
| SETTLER | 0.64 / 0.69 | 0.70 / 0.68 | 0.40 / 0.49 | 1.74 / 1.85 |
| TRADER | 0.66 / 0.41 | 1.01 / 0.79 | 0.68 / 0.62 | 2.35 / 1.82 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| MAYOR | 70 | 31.0 |
| SETTLER | 64 | 28.6 |
| CRAFTSMAN | 50 | 26.0 |
| CAPTAIN | 23 | 23.2 |
| BUILDER | 52 | 23.1 |
| TRADER | 9 | 22.2 |
| PROSPECTOR | 52 | 14.7 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CITY_HALL | 16 | 62.5 | 23.0 | 14.3 |
| GUILD_HALL | 57 | 51.8 | 19.2 | 12.0 |
| FORTRESS | 47 | 49.6 | 20.8 | 12.5 |
| SMALL_INDIGO_PLANT | 319 | 25.1 | 0.0 | 3.1 |
| FACTORY | 78 | 37.0 | 21.1 | 12.0 |
| COFFEE_ROASTER | 160 | 32.8 | 17.2 | 8.2 |
| SMALL_MARKET | 160 | 28.8 | 21.2 | 1.4 |
| OFFICE | 45 | 30.0 | 24.2 | 14.0 |
| HARBOR | 33 | 29.8 | 24.4 | 12.8 |
| SMALL_WAREHOUSE | 149 | 27.7 | 22.6 | 9.1 |
| LARGE_MARKET | 93 | 28.3 | 23.6 | 4.5 |
| RESIDENCE | 9 | 27.8 | 24.9 | 14.2 |
| HOSPICE | 149 | 25.5 | 24.6 | 11.3 |
| WHARF | 29 | 24.1 | 25.1 | 12.9 |
| CONSTRUCTION_HUT | 53 | 23.9 | 25.2 | 7.5 |
| TOBACCO_STORAGE | 238 | 24.3 | 27.0 | 8.2 |
| LARGE_SUGAR_MILL | 159 | 22.4 | 27.5 | 5.3 |
| LARGE_WAREHOUSE | 22 | 19.7 | 25.4 | 13.5 |
| CUSTOMS_HOUSE | 8 | 18.8 | 25.2 | 14.0 |
| SMALL_SUGAR_MILL | 158 | 21.4 | 28.5 | 4.4 |
| LARGE_INDIGO_PLANT | 160 | 20.3 | 29.7 | 6.0 |
| HACIENDA | 154 | 20.1 | 29.5 | 6.9 |
| UNIVERSITY | 3 | 0.0 | 25.2 | 16.0 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 154 | 27.9 |
| SMALL_INDIGO_PLANT | 106 | 25.2 |
| LARGE_MARKET | 30 | 19.4 |
| LARGE_SUGAR_MILL | 20 | 10.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 68 | 13.5 |
| COFFEE | 66 | 28.5 |
| QUARRY | 64 | 28.6 |
| SUGAR | 59 | 24.6 |
| TOBACCO | 33 | 30.8 |
| INDIGO | 30 | 30.0 |

# Self-play results: 80 games, 4 players

- average length: 15.6 rounds, 604 s per game
- game ended by: end of workers 64, end of export points 11, end of building spaces 5
- average winning score: 40.2
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v51 | 80 | 21.5 | 36.2 |
| v57 | 80 | 24.0 | 36.1 |
| v59 | 80 | 33.3 | 37.3 |
| v60 | 80 | 21.2 | 36.0 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 14.0 | 35.1 |
| 1 | 28.1 | 36.6 |
| 2 | 33.3 | 37.2 |
| 3 | 24.6 | 36.7 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 40.00 | 34.74 |
| VP from shipping | 20.91 | 20.26 |
| VP from buildings | 14.92 | 13.02 |
| large building bonus VP | 4.17 | 1.45 |
| doubloons left | 1.72 | 2.04 |
| buildings | 7.48 | 7.09 |
| large buildings | 0.72 | 0.28 |
| plantations | 9.22 | 9.13 |
| quarries | 0.43 | 0.39 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 73 | 34.5 | 38.1 |
| balanced | 100 | 28.0 | 35.1 |
| shipper (>60% shipping) | 147 | 18.3 | 36.4 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 209 | 16.1 |
| 1 | 92 | 38.4 |
| 2 | 15 | 60.0 |
| 3+ | 4 | 50.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.74 / 0.98 | 0.93 / 0.87 | 0.90 / 0.87 | 2.57 / 2.72 |
| CAPTAIN | 0.61 / 0.63 | 1.17 / 1.11 | 0.98 / 1.09 | 2.76 / 2.84 |
| CRAFTSMAN | 0.85 / 0.82 | 0.68 / 0.91 | 0.50 / 0.47 | 2.03 / 2.21 |
| MAYOR | 0.87 / 0.79 | 0.96 / 0.92 | 0.71 / 0.68 | 2.54 / 2.39 |
| PROSPECTOR | 0.66 / 0.67 | 0.78 / 0.75 | 0.40 / 0.32 | 1.84 / 1.74 |
| SETTLER | 0.70 / 0.65 | 0.57 / 0.74 | 0.42 / 0.49 | 1.69 / 1.88 |
| TRADER | 0.55 / 0.46 | 0.90 / 0.71 | 0.72 / 0.66 | 2.18 / 1.82 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| CRAFTSMAN | 65 | 29.0 |
| SETTLER | 44 | 28.4 |
| MAYOR | 77 | 27.3 |
| PROSPECTOR | 38 | 27.2 |
| TRADER | 2 | 25.0 |
| CAPTAIN | 27 | 23.5 |
| BUILDER | 67 | 15.7 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CITY_HALL | 12 | 58.3 | 23.7 | 14.7 |
| GUILD_HALL | 50 | 47.3 | 20.9 | 12.1 |
| SMALL_INDIGO_PLANT | 320 | 25.0 | 0.0 | 2.4 |
| FORTRESS | 44 | 44.7 | 21.9 | 12.9 |
| RESIDENCE | 13 | 42.3 | 24.3 | 14.2 |
| COFFEE_ROASTER | 154 | 31.0 | 19.5 | 9.4 |
| FACTORY | 69 | 31.4 | 23.2 | 12.9 |
| HARBOR | 30 | 31.1 | 24.4 | 13.8 |
| HACIENDA | 159 | 27.5 | 22.6 | 5.9 |
| SMALL_SUGAR_MILL | 160 | 26.5 | 23.5 | 3.8 |
| SMALL_WAREHOUSE | 153 | 25.2 | 24.9 | 8.9 |
| HOSPICE | 146 | 24.9 | 25.1 | 11.2 |
| LARGE_SUGAR_MILL | 160 | 24.6 | 25.4 | 5.3 |
| LARGE_WAREHOUSE | 16 | 24.0 | 25.1 | 13.5 |
| LARGE_MARKET | 82 | 23.8 | 25.4 | 4.7 |
| CUSTOMS_HOUSE | 15 | 23.3 | 25.1 | 15.2 |
| TOBACCO_STORAGE | 233 | 24.4 | 26.6 | 8.8 |
| SMALL_MARKET | 160 | 23.2 | 26.8 | 1.2 |
| WHARF | 25 | 21.3 | 25.3 | 13.6 |
| OFFICE | 59 | 21.5 | 25.8 | 14.5 |
| LARGE_INDIGO_PLANT | 160 | 19.3 | 30.7 | 6.2 |
| CONSTRUCTION_HUT | 86 | 16.5 | 28.1 | 7.1 |
| UNIVERSITY | 2 | 0.0 | 25.2 | 16.0 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 158 | 22.9 |
| SMALL_INDIGO_PLANT | 130 | 28.6 |
| LARGE_SUGAR_MILL | 19 | 28.1 |
| LARGE_MARKET | 8 | 12.5 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 90 | 23.7 |
| QUARRY | 66 | 29.3 |
| SUGAR | 59 | 29.1 |
| INDIGO | 37 | 22.5 |
| COFFEE | 36 | 22.2 |
| TOBACCO | 32 | 18.2 |

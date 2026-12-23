# Self-play results: 80 games, 4 players

- average length: 15.9 rounds, 835 s per game
- game ended by: end of workers 64, end of export points 11, end of building spaces 5
- average winning score: 40.5
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 80 | 21.0 | 33.8 |
| v37 | 80 | 16.9 | 34.5 |
| v40 | 80 | 30.4 | 35.5 |
| v41 | 80 | 31.7 | 35.5 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 24.8 | 34.1 |
| 1 | 26.7 | 34.2 |
| 2 | 22.9 | 35.5 |
| 3 | 25.6 | 35.4 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.76 | 32.94 |
| VP from shipping | 18.90 | 18.44 |
| VP from buildings | 15.91 | 13.07 |
| large building bonus VP | 4.95 | 1.43 |
| doubloons left | 1.97 | 1.99 |
| buildings | 7.67 | 7.07 |
| large buildings | 0.86 | 0.30 |
| plantations | 8.95 | 9.32 |
| quarries | 0.61 | 0.47 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 85 | 44.5 | 36.0 |
| balanced | 125 | 21.7 | 33.6 |
| shipper (>60% shipping) | 110 | 13.6 | 35.3 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 204 | 14.0 |
| 1 | 91 | 36.8 |
| 2 | 22 | 68.2 |
| 3+ | 3 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.89 / 0.84 | 1.14 / 0.90 | 0.86 / 0.83 | 2.89 / 2.57 |
| CAPTAIN | 0.62 / 0.64 | 0.95 / 1.00 | 0.98 / 1.06 | 2.56 / 2.71 |
| CRAFTSMAN | 0.61 / 0.80 | 0.67 / 0.87 | 0.55 / 0.47 | 1.83 / 2.15 |
| MAYOR | 0.93 / 0.78 | 0.76 / 0.87 | 0.67 / 0.70 | 2.36 / 2.35 |
| PROSPECTOR | 0.73 / 0.78 | 0.85 / 0.78 | 0.50 / 0.38 | 2.08 / 1.94 |
| SETTLER | 0.73 / 0.64 | 0.64 / 0.77 | 0.60 / 0.60 | 1.97 / 2.01 |
| TRADER | 0.49 / 0.51 | 0.99 / 0.80 | 0.66 / 0.84 | 2.14 / 2.16 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 55 | 39.7 |
| PROSPECTOR | 61 | 25.1 |
| MAYOR | 68 | 25.0 |
| CRAFTSMAN | 42 | 22.2 |
| BUILDER | 62 | 20.2 |
| TRADER | 10 | 15.0 |
| CAPTAIN | 22 | 11.4 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| GUILD_HALL | 52 | 60.6 | 18.1 | 12.4 |
| UNIVERSITY | 5 | 60.0 | 24.4 | 17.4 |
| CITY_HALL | 16 | 50.0 | 23.7 | 14.3 |
| RESIDENCE | 17 | 47.1 | 23.8 | 13.5 |
| CUSTOMS_HOUSE | 15 | 46.7 | 23.9 | 14.5 |
| FORTRESS | 46 | 43.5 | 21.9 | 13.0 |
| COFFEE_ROASTER | 145 | 31.5 | 19.6 | 9.4 |
| TOBACCO_STORAGE | 236 | 27.1 | 19.0 | 8.1 |
| WHARF | 29 | 30.5 | 24.5 | 13.4 |
| LARGE_SUGAR_MILL | 160 | 27.4 | 22.6 | 5.4 |
| LARGE_WAREHOUSE | 17 | 29.4 | 24.8 | 13.1 |
| LARGE_MARKET | 92 | 27.4 | 24.0 | 5.8 |
| SMALL_SUGAR_MILL | 160 | 26.1 | 23.9 | 4.4 |
| OFFICE | 77 | 26.4 | 24.6 | 14.6 |
| FACTORY | 72 | 25.5 | 24.9 | 13.5 |
| SMALL_MARKET | 160 | 25.2 | 24.8 | 1.2 |
| HARBOR | 26 | 23.1 | 25.2 | 13.0 |
| SMALL_WAREHOUSE | 144 | 23.4 | 26.3 | 9.0 |
| HOSPICE | 148 | 21.8 | 27.7 | 10.8 |
| LARGE_INDIGO_PLANT | 160 | 21.4 | 28.6 | 6.0 |
| HACIENDA | 153 | 19.5 | 30.0 | 7.2 |
| CONSTRUCTION_HUT | 69 | 15.9 | 27.5 | 7.4 |
| SMALL_INDIGO_PLANT | 316 | 24.7 | 50.0 | 2.9 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 158 | 25.5 |
| SMALL_INDIGO_PLANT | 124 | 25.0 |
| LARGE_SUGAR_MILL | 22 | 13.6 |
| LARGE_MARKET | 10 | 23.3 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 71 | 39.9 |
| CORN | 69 | 23.9 |
| COFFEE | 62 | 20.7 |
| TOBACCO | 44 | 13.3 |
| SUGAR | 40 | 18.8 |
| INDIGO | 34 | 26.5 |

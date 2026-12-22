# Self-play results: 50 games, 4 players

- average length: 15.5 rounds, 817 s per game
- game ended by: end of workers 41, end of export points 7, end of building spaces 2
- average winning score: 40.5
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v15 | 50 | 16.0 | 33.6 |
| v16 | 50 | 24.7 | 35.2 |
| v20 | 50 | 17.7 | 34.5 |
| v21 | 50 | 41.7 | 37.0 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 21.7 | 34.6 |
| 1 | 33.0 | 35.3 |
| 2 | 28.7 | 35.6 |
| 3 | 16.7 | 34.7 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 40.29 | 32.94 |
| VP from shipping | 19.76 | 19.12 |
| VP from buildings | 15.48 | 12.58 |
| large building bonus VP | 5.05 | 1.23 |
| doubloons left | 2.97 | 2.94 |
| buildings | 7.72 | 6.99 |
| large buildings | 0.91 | 0.23 |
| plantations | 8.57 | 8.89 |
| quarries | 0.53 | 0.35 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 52 | 48.7 | 35.8 |
| balanced | 66 | 17.2 | 35.2 |
| shipper (>60% shipping) | 82 | 16.3 | 34.6 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 126 | 10.2 |
| 1 | 63 | 46.3 |
| 2 | 10 | 70.0 |
| 3+ | 1 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 1.07 / 0.89 | 1.00 / 0.92 | 0.79 / 0.70 | 2.86 / 2.51 |
| CAPTAIN | 0.66 / 0.63 | 1.03 / 0.98 | 0.79 / 1.01 | 2.48 / 2.63 |
| CRAFTSMAN | 0.64 / 0.84 | 0.88 / 0.93 | 0.59 / 0.55 | 2.10 / 2.32 |
| MAYOR | 0.97 / 0.77 | 0.83 / 0.87 | 0.62 / 0.65 | 2.41 / 2.29 |
| PROSPECTOR | 0.55 / 0.79 | 0.84 / 0.77 | 0.43 / 0.54 | 1.83 / 2.09 |
| SETTLER | 0.76 / 0.54 | 0.50 / 0.76 | 0.34 / 0.51 | 1.60 / 1.81 |
| TRADER | 0.36 / 0.54 | 0.91 / 0.77 | 1.02 / 0.56 | 2.29 / 1.87 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| TRADER | 1 | 100.0 |
| SETTLER | 27 | 45.7 |
| CAPTAIN | 16 | 33.3 |
| MAYOR | 37 | 29.7 |
| BUILDER | 49 | 23.1 |
| PROSPECTOR | 43 | 15.1 |
| CRAFTSMAN | 27 | 9.3 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CITY_HALL | 12 | 62.5 | 22.6 | 13.2 |
| FORTRESS | 29 | 58.0 | 19.4 | 12.7 |
| RESIDENCE | 6 | 58.3 | 24.0 | 12.5 |
| CUSTOMS_HOUSE | 9 | 55.6 | 23.6 | 15.0 |
| GUILD_HALL | 30 | 44.4 | 21.6 | 12.9 |
| SMALL_MARKET | 100 | 34.7 | 15.3 | 1.0 |
| HARBOR | 7 | 42.9 | 24.4 | 12.0 |
| COFFEE_ROASTER | 124 | 30.8 | 15.6 | 10.2 |
| WHARF | 13 | 35.9 | 24.2 | 13.9 |
| SMALL_WAREHOUSE | 96 | 30.9 | 19.6 | 8.2 |
| TOBACCO_STORAGE | 143 | 27.7 | 18.1 | 8.8 |
| LARGE_MARKET | 55 | 31.8 | 22.4 | 7.7 |
| LARGE_WAREHOUSE | 3 | 33.3 | 24.9 | 14.3 |
| CONSTRUCTION_HUT | 87 | 25.1 | 24.9 | 9.1 |
| OFFICE | 20 | 25.0 | 25.0 | 15.3 |
| FACTORY | 25 | 20.0 | 25.7 | 14.2 |
| SMALL_SUGAR_MILL | 100 | 21.3 | 28.7 | 3.8 |
| HACIENDA | 99 | 21.0 | 28.9 | 6.5 |
| HOSPICE | 85 | 20.4 | 28.4 | 11.8 |
| LARGE_SUGAR_MILL | 99 | 19.9 | 30.0 | 6.4 |
| LARGE_INDIGO_PLANT | 100 | 16.8 | 33.2 | 1.2 |
| SMALL_INDIGO_PLANT | 199 | 24.6 | 100.0 | 3.7 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 99 | 34.0 |
| LARGE_INDIGO_PLANT | 94 | 14.7 |
| LARGE_SUGAR_MILL | 7 | 35.7 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| INDIGO | 50 | 14.7 |
| QUARRY | 45 | 37.4 |
| CORN | 43 | 25.2 |
| COFFEE | 27 | 22.2 |
| TOBACCO | 22 | 22.7 |
| SUGAR | 13 | 30.8 |

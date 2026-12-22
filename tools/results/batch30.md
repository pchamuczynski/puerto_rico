# Self-play results: 50 games, 4 players

- average length: 15.3 rounds, 733 s per game
- game ended by: end of workers 37, end of export points 10, end of building spaces 3
- average winning score: 39.2
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v16 | 50 | 31.7 | 34.8 |
| v25 | 50 | 20.0 | 33.2 |
| v27 | 50 | 17.7 | 33.4 |
| v28 | 50 | 30.7 | 34.2 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 18.7 | 32.5 |
| 1 | 26.7 | 33.8 |
| 2 | 28.0 | 35.1 |
| 3 | 26.7 | 34.2 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 38.70 | 32.03 |
| VP from shipping | 18.71 | 18.82 |
| VP from buildings | 15.48 | 12.33 |
| large building bonus VP | 4.50 | 0.88 |
| doubloons left | 2.34 | 2.38 |
| buildings | 7.71 | 6.97 |
| large buildings | 0.73 | 0.19 |
| plantations | 8.57 | 9.15 |
| quarries | 0.71 | 0.40 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 43 | 44.6 | 34.1 |
| balanced | 80 | 25.4 | 33.1 |
| shipper (>60% shipping) | 77 | 13.6 | 34.7 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 140 | 14.5 |
| 1 | 53 | 44.7 |
| 2 | 6 | 83.3 |
| 3+ | 1 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.71 / 1.02 | 0.98 / 0.88 | 0.54 / 0.78 | 2.23 / 2.69 |
| CAPTAIN | 0.64 / 0.56 | 1.00 / 0.97 | 1.02 / 0.83 | 2.66 / 2.35 |
| CRAFTSMAN | 0.71 / 0.76 | 0.86 / 0.85 | 0.45 / 0.53 | 2.02 / 2.15 |
| MAYOR | 0.77 / 0.94 | 0.80 / 0.94 | 0.71 / 0.55 | 2.29 / 2.44 |
| PROSPECTOR | 0.73 / 0.65 | 0.79 / 0.89 | 0.29 / 0.55 | 1.80 / 2.09 |
| SETTLER | 1.00 / 0.58 | 0.62 / 0.68 | 0.48 / 0.47 | 2.11 / 1.73 |
| TRADER | 0.43 / 0.48 | 0.95 / 0.78 | 0.75 / 0.59 | 2.12 / 1.85 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 40 | 48.3 |
| PROSPECTOR | 35 | 32.9 |
| BUILDER | 41 | 20.3 |
| CRAFTSMAN | 31 | 17.2 |
| TRADER | 4 | 12.5 |
| MAYOR | 44 | 11.4 |
| CAPTAIN | 5 | 0.0 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CITY_HALL | 3 | 100.0 | 23.9 | 14.3 |
| CUSTOMS_HOUSE | 5 | 70.0 | 23.8 | 15.6 |
| GUILD_HALL | 30 | 59.4 | 18.9 | 12.0 |
| LARGE_WAREHOUSE | 5 | 60.0 | 24.1 | 13.8 |
| UNIVERSITY | 2 | 50.0 | 24.7 | 18.0 |
| SMALL_INDIGO_PLANT | 200 | 25.0 | 0.0 | 2.9 |
| FORTRESS | 23 | 44.9 | 22.4 | 13.6 |
| FACTORY | 42 | 38.9 | 21.3 | 13.7 |
| LARGE_MARKET | 52 | 33.3 | 22.1 | 6.0 |
| CONSTRUCTION_HUT | 87 | 30.7 | 20.6 | 9.3 |
| COFFEE_ROASTER | 111 | 29.4 | 19.5 | 9.3 |
| WHARF | 13 | 30.8 | 24.6 | 13.0 |
| TOBACCO_STORAGE | 135 | 26.4 | 22.1 | 8.5 |
| RESIDENCE | 7 | 28.6 | 24.9 | 15.1 |
| SMALL_MARKET | 100 | 26.7 | 23.3 | 1.2 |
| OFFICE | 32 | 27.6 | 24.5 | 14.8 |
| HARBOR | 12 | 27.8 | 24.8 | 13.6 |
| LARGE_INDIGO_PLANT | 100 | 26.2 | 23.8 | 4.3 |
| SMALL_SUGAR_MILL | 100 | 23.8 | 26.2 | 3.8 |
| HOSPICE | 84 | 20.4 | 28.3 | 11.4 |
| LARGE_SUGAR_MILL | 99 | 19.9 | 30.0 | 6.2 |
| SMALL_WAREHOUSE | 97 | 18.9 | 30.7 | 8.0 |
| HACIENDA | 97 | 18.9 | 30.7 | 5.9 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 98 | 27.2 |
| SMALL_INDIGO_PLANT | 66 | 19.4 |
| LARGE_SUGAR_MILL | 15 | 23.3 |
| LARGE_INDIGO_PLANT | 13 | 38.5 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 42 | 48.4 |
| COFFEE | 41 | 16.7 |
| CORN | 40 | 19.6 |
| INDIGO | 34 | 25.0 |
| TOBACCO | 22 | 11.4 |
| SUGAR | 21 | 19.0 |

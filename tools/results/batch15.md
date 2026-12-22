# Self-play results: 50 games, 4 players

- average length: 15.7 rounds, 733 s per game
- game ended by: end of workers 32, end of export points 17, end of building spaces 1
- average winning score: 41.3
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v1 | 100 | 23.7 | 36.5 |
| v3 | 100 | 26.3 | 36.2 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 23.7 | 36.6 |
| 1 | 17.7 | 34.9 |
| 2 | 25.0 | 36.5 |
| 3 | 33.7 | 37.3 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 40.16 | 34.79 |
| VP from shipping | 22.58 | 21.20 |
| VP from buildings | 14.14 | 12.38 |
| large building bonus VP | 3.44 | 1.22 |
| doubloons left | 3.42 | 3.20 |
| buildings | 7.09 | 6.90 |
| large buildings | 0.67 | 0.27 |
| plantations | 8.98 | 9.55 |
| quarries | 0.18 | 0.16 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 24 | 54.2 | 36.7 |
| balanced | 78 | 19.2 | 35.6 |
| shipper (>60% shipping) | 98 | 22.4 | 36.8 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 137 | 16.8 |
| 1 | 49 | 35.7 |
| 2 | 14 | 67.9 |
| 3+ | 0 | 0.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.91 / 0.89 | 0.86 / 0.93 | 0.79 / 0.59 | 2.56 / 2.41 |
| CAPTAIN | 0.68 / 0.62 | 0.86 / 1.06 | 0.98 / 0.87 | 2.53 / 2.55 |
| CRAFTSMAN | 0.86 / 0.79 | 0.75 / 0.94 | 0.63 / 0.73 | 2.25 / 2.45 |
| MAYOR | 0.81 / 0.73 | 0.86 / 0.80 | 0.46 / 0.73 | 2.12 / 2.25 |
| PROSPECTOR | 0.58 / 0.76 | 0.93 / 0.83 | 0.46 / 0.67 | 1.96 / 2.27 |
| SETTLER | 0.70 / 0.70 | 0.89 / 0.66 | 0.56 / 0.44 | 2.16 / 1.80 |
| TRADER | 0.46 / 0.52 | 0.84 / 0.78 | 0.63 / 0.75 | 1.93 / 2.05 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| CAPTAIN | 14 | 35.7 |
| CRAFTSMAN | 34 | 35.3 |
| MAYOR | 43 | 27.5 |
| SETTLER | 32 | 21.4 |
| BUILDER | 28 | 20.8 |
| PROSPECTOR | 42 | 17.9 |
| TRADER | 7 | 14.3 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CUSTOMS_HOUSE | 11 | 68.2 | 22.5 | 15.0 |
| GUILD_HALL | 31 | 59.7 | 18.6 | 13.2 |
| FACTORY | 18 | 47.2 | 22.8 | 12.4 |
| COFFEE_ROASTER | 116 | 30.9 | 16.9 | 10.1 |
| RESIDENCE | 8 | 37.5 | 24.5 | 14.0 |
| WHARF | 16 | 31.2 | 24.5 | 13.6 |
| LARGE_SUGAR_MILL | 100 | 27.8 | 22.2 | 4.5 |
| TOBACCO_STORAGE | 143 | 26.5 | 21.3 | 8.7 |
| FORTRESS | 23 | 28.3 | 24.6 | 14.6 |
| SMALL_MARKET | 100 | 26.7 | 23.3 | 2.6 |
| SMALL_WAREHOUSE | 88 | 26.5 | 23.8 | 8.4 |
| HOSPICE | 84 | 25.6 | 24.6 | 10.3 |
| CITY_HALL | 4 | 25.0 | 25.0 | 15.5 |
| LARGE_INDIGO_PLANT | 100 | 22.8 | 27.2 | 1.6 |
| LARGE_MARKET | 52 | 21.2 | 26.4 | 13.1 |
| LARGE_WAREHOUSE | 8 | 18.8 | 25.3 | 13.4 |
| SMALL_SUGAR_MILL | 100 | 20.2 | 29.8 | 4.4 |
| HARBOR | 7 | 14.3 | 25.4 | 12.7 |
| HACIENDA | 93 | 18.6 | 30.5 | 7.5 |
| CONSTRUCTION_HUT | 83 | 17.9 | 30.1 | 10.0 |
| OFFICE | 8 | 12.5 | 25.5 | 14.8 |
| UNIVERSITY | 1 | 0.0 | 25.1 | 16.0 |
| SMALL_INDIGO_PLANT | 197 | 24.6 | 50.0 | 4.1 |

## First building bought

| building | player-games | win % |
|---|---|---|
| LARGE_INDIGO_PLANT | 96 | 21.7 |
| SMALL_INDIGO_PLANT | 39 | 29.1 |
| LARGE_SUGAR_MILL | 34 | 19.1 |
| SMALL_MARKET | 17 | 40.2 |
| TOBACCO_STORAGE | 7 | 28.6 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 45 | 23.0 |
| TOBACCO | 38 | 23.2 |
| COFFEE | 38 | 22.4 |
| SUGAR | 36 | 19.4 |
| INDIGO | 28 | 35.7 |
| QUARRY | 15 | 35.6 |

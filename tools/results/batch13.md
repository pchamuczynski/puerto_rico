# Self-play results: 50 games, 4 players

- average length: 15.9 rounds, 683 s per game
- game ended by: end of workers 37, end of export points 11, end of building spaces 2
- average winning score: 41.3
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v1 | 100 | 25.5 | 35.6 |
| v3 | 100 | 24.5 | 36.9 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 25.7 | 36.4 |
| 1 | 24.3 | 36.3 |
| 2 | 22.7 | 35.6 |
| 3 | 27.3 | 36.4 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 40.09 | 34.63 |
| VP from shipping | 21.90 | 20.77 |
| VP from buildings | 14.43 | 12.49 |
| large building bonus VP | 3.76 | 1.37 |
| doubloons left | 2.60 | 2.82 |
| buildings | 7.45 | 6.90 |
| large buildings | 0.62 | 0.25 |
| plantations | 8.98 | 9.48 |
| quarries | 0.31 | 0.20 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 32 | 32.8 | 36.7 |
| balanced | 75 | 33.8 | 37.2 |
| shipper (>60% shipping) | 93 | 15.2 | 35.3 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 136 | 15.8 |
| 1 | 56 | 42.9 |
| 2 | 8 | 56.2 |
| 3+ | 0 | 0.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 1.03 / 0.83 | 0.84 / 0.91 | 0.62 / 0.73 | 2.50 / 2.46 |
| CAPTAIN | 0.67 / 0.58 | 1.10 / 0.99 | 1.05 / 1.00 | 2.83 / 2.57 |
| CRAFTSMAN | 0.66 / 0.82 | 0.88 / 0.82 | 0.60 / 0.63 | 2.14 / 2.27 |
| MAYOR | 0.90 / 0.77 | 0.90 / 0.84 | 0.66 / 0.64 | 2.45 / 2.25 |
| PROSPECTOR | 0.64 / 0.76 | 0.78 / 0.83 | 0.57 / 0.65 | 1.98 / 2.24 |
| SETTLER | 0.67 / 0.76 | 0.69 / 0.73 | 0.40 / 0.54 | 1.76 / 2.03 |
| TRADER | 0.43 / 0.47 | 0.81 / 0.88 | 0.81 / 0.75 | 2.05 / 2.10 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| TRADER | 2 | 100.0 |
| CAPTAIN | 13 | 50.0 |
| SETTLER | 35 | 31.9 |
| MAYOR | 42 | 25.4 |
| PROSPECTOR | 45 | 21.9 |
| CRAFTSMAN | 33 | 19.7 |
| BUILDER | 30 | 11.1 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| GUILD_HALL | 30 | 65.0 | 17.9 | 13.5 |
| CITY_HALL | 4 | 50.0 | 24.5 | 14.8 |
| COFFEE_ROASTER | 125 | 30.4 | 16.0 | 10.7 |
| WHARF | 13 | 38.5 | 24.1 | 13.2 |
| SMALL_MARKET | 100 | 31.8 | 18.2 | 2.5 |
| FORTRESS | 18 | 36.1 | 23.9 | 13.4 |
| SMALL_SUGAR_MILL | 100 | 31.0 | 19.0 | 4.3 |
| HARBOR | 12 | 36.1 | 24.3 | 12.8 |
| TOBACCO_STORAGE | 139 | 26.9 | 20.8 | 8.1 |
| OFFICE | 16 | 28.1 | 24.7 | 15.6 |
| SMALL_WAREHOUSE | 90 | 26.7 | 23.6 | 8.7 |
| CUSTOMS_HOUSE | 9 | 27.8 | 24.9 | 15.1 |
| LARGE_MARKET | 45 | 24.4 | 25.2 | 12.4 |
| LARGE_INDIGO_PLANT | 100 | 24.3 | 25.7 | 1.5 |
| RESIDENCE | 11 | 22.7 | 25.1 | 14.8 |
| CONSTRUCTION_HUT | 90 | 23.1 | 26.5 | 9.6 |
| HOSPICE | 83 | 22.9 | 26.5 | 10.7 |
| LARGE_SUGAR_MILL | 99 | 22.4 | 27.6 | 4.7 |
| FACTORY | 27 | 19.8 | 25.8 | 14.6 |
| LARGE_WAREHOUSE | 7 | 14.3 | 25.4 | 13.7 |
| HACIENDA | 96 | 14.6 | 34.6 | 6.9 |
| SMALL_INDIGO_PLANT | 198 | 24.7 | 50.0 | 4.6 |

## First building bought

| building | player-games | win % |
|---|---|---|
| LARGE_INDIGO_PLANT | 97 | 23.7 |
| SMALL_INDIGO_PLANT | 35 | 21.0 |
| LARGE_SUGAR_MILL | 28 | 11.9 |
| SMALL_MARKET | 18 | 21.3 |
| TOBACCO_STORAGE | 11 | 54.5 |
| SMALL_SUGAR_MILL | 8 | 75.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 48 | 31.6 |
| TOBACCO | 41 | 24.8 |
| COFFEE | 37 | 19.8 |
| SUGAR | 36 | 27.8 |
| INDIGO | 26 | 12.8 |
| QUARRY | 12 | 33.3 |

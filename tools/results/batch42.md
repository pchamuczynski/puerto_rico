# Self-play results: 80 games, 4 players

- average length: 15.8 rounds, 852 s per game
- game ended by: end of workers 65, end of export points 9, end of building spaces 6
- average winning score: 40.6
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 80 | 27.3 | 34.7 |
| v30 | 80 | 24.2 | 35.7 |
| v33 | 80 | 25.6 | 35.3 |
| v34 | 80 | 22.9 | 35.4 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 21.0 | 33.5 |
| 1 | 17.9 | 35.1 |
| 2 | 34.4 | 36.2 |
| 3 | 26.7 | 36.3 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 39.84 | 33.43 |
| VP from shipping | 19.26 | 19.07 |
| VP from buildings | 15.97 | 13.02 |
| large building bonus VP | 4.61 | 1.33 |
| doubloons left | 2.27 | 2.15 |
| buildings | 7.71 | 7.00 |
| large buildings | 0.86 | 0.26 |
| plantations | 8.98 | 9.21 |
| quarries | 0.52 | 0.39 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 86 | 40.7 | 37.0 |
| balanced | 102 | 22.9 | 34.5 |
| shipper (>60% shipping) | 132 | 16.4 | 34.7 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 212 | 14.6 |
| 1 | 80 | 35.6 |
| 2 | 25 | 70.0 |
| 3+ | 3 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.78 / 0.87 | 0.78 / 0.97 | 0.68 / 0.88 | 2.25 / 2.71 |
| CAPTAIN | 0.53 / 0.67 | 0.97 / 1.06 | 0.71 / 1.11 | 2.21 / 2.84 |
| CRAFTSMAN | 0.78 / 0.72 | 0.78 / 0.89 | 0.54 / 0.52 | 2.11 / 2.14 |
| MAYOR | 0.90 / 0.76 | 0.99 / 0.83 | 0.74 / 0.61 | 2.63 / 2.21 |
| PROSPECTOR | 0.75 / 0.77 | 0.88 / 0.74 | 0.50 / 0.41 | 2.13 / 1.92 |
| SETTLER | 0.76 / 0.68 | 0.62 / 0.67 | 0.51 / 0.59 | 1.89 / 1.94 |
| TRADER | 0.49 / 0.53 | 0.98 / 0.83 | 1.00 / 0.66 | 2.47 / 2.02 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 59 | 39.5 |
| CRAFTSMAN | 43 | 31.4 |
| PROSPECTOR | 64 | 24.7 |
| BUILDER | 52 | 23.1 |
| MAYOR | 60 | 20.6 |
| TRADER | 11 | 9.1 |
| CAPTAIN | 31 | 6.5 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| CITY_HALL | 16 | 68.8 | 22.7 | 14.8 |
| FORTRESS | 40 | 56.2 | 20.5 | 12.8 |
| GUILD_HALL | 54 | 50.0 | 19.9 | 12.4 |
| CUSTOMS_HOUSE | 15 | 53.3 | 23.6 | 14.7 |
| SMALL_INDIGO_PLANT | 320 | 25.0 | 0.0 | 3.2 |
| LARGE_WAREHOUSE | 12 | 45.8 | 24.2 | 13.0 |
| LARGE_MARKET | 91 | 36.1 | 20.6 | 5.0 |
| WHARF | 34 | 38.2 | 23.4 | 13.6 |
| COFFEE_ROASTER | 162 | 30.1 | 19.7 | 9.5 |
| TOBACCO_STORAGE | 235 | 27.7 | 17.5 | 8.2 |
| UNIVERSITY | 6 | 33.3 | 24.8 | 16.8 |
| SMALL_MARKET | 160 | 28.6 | 21.4 | 1.4 |
| RESIDENCE | 14 | 28.6 | 24.8 | 14.4 |
| SMALL_SUGAR_MILL | 158 | 26.4 | 23.7 | 4.8 |
| FACTORY | 72 | 25.7 | 24.8 | 13.2 |
| SMALL_WAREHOUSE | 140 | 23.7 | 26.0 | 9.2 |
| LARGE_INDIGO_PLANT | 160 | 23.5 | 26.5 | 6.4 |
| HOSPICE | 140 | 21.9 | 27.4 | 11.6 |
| CONSTRUCTION_HUT | 64 | 20.6 | 26.1 | 8.0 |
| HACIENDA | 152 | 21.2 | 28.5 | 7.0 |
| HARBOR | 35 | 18.1 | 25.8 | 13.6 |
| OFFICE | 65 | 16.9 | 27.1 | 14.6 |
| LARGE_SUGAR_MILL | 160 | 19.6 | 30.4 | 4.9 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 159 | 28.2 |
| SMALL_INDIGO_PLANT | 101 | 24.4 |
| LARGE_SUGAR_MILL | 32 | 17.2 |
| LARGE_MARKET | 19 | 26.3 |
| TOBACCO_STORAGE | 6 | 0.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 72 | 38.0 |
| CORN | 66 | 19.7 |
| COFFEE | 63 | 21.2 |
| TOBACCO | 54 | 22.8 |
| SUGAR | 40 | 18.8 |
| INDIGO | 25 | 26.0 |

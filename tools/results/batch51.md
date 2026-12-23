# Self-play results: 80 games, 4 players

- average length: 15.6 rounds, 780 s per game
- game ended by: end of workers 64, end of export points 11, end of building spaces 5
- average winning score: 39.5
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 80 | 20.6 | 34.5 |
| v48 | 80 | 24.6 | 33.9 |
| v49 | 80 | 19.0 | 33.0 |
| v50 | 80 | 35.8 | 36.6 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 24.0 | 34.1 |
| 1 | 16.2 | 33.2 |
| 2 | 29.0 | 35.3 |
| 3 | 30.8 | 35.4 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 38.70 | 32.79 |
| VP from shipping | 18.89 | 18.74 |
| VP from buildings | 15.42 | 12.77 |
| large building bonus VP | 4.39 | 1.29 |
| doubloons left | 2.55 | 2.00 |
| buildings | 7.53 | 6.93 |
| large buildings | 0.74 | 0.24 |
| plantations | 9.20 | 9.40 |
| quarries | 0.39 | 0.40 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 82 | 46.3 | 36.0 |
| balanced | 109 | 22.3 | 33.8 |
| shipper (>60% shipping) | 129 | 13.7 | 34.2 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 218 | 14.8 |
| 1 | 83 | 40.8 |
| 2 | 16 | 75.0 |
| 3+ | 3 | 66.7 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.84 / 0.94 | 0.91 / 0.85 | 0.61 / 0.88 | 2.37 / 2.67 |
| CAPTAIN | 0.63 / 0.59 | 0.99 / 1.02 | 0.67 / 1.06 | 2.29 / 2.67 |
| CRAFTSMAN | 0.83 / 0.76 | 0.68 / 0.92 | 0.49 / 0.44 | 2.00 / 2.12 |
| MAYOR | 0.87 / 0.81 | 1.01 / 0.77 | 0.80 / 0.67 | 2.68 / 2.25 |
| PROSPECTOR | 0.65 / 0.76 | 0.89 / 0.83 | 0.49 / 0.39 | 2.03 / 1.98 |
| SETTLER | 0.58 / 0.67 | 0.57 / 0.78 | 0.52 / 0.60 | 1.67 / 2.05 |
| TRADER | 0.60 / 0.47 | 0.95 / 0.83 | 0.80 / 0.62 | 2.34 / 1.92 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| BUILDER | 62 | 33.3 |
| CRAFTSMAN | 46 | 29.3 |
| PROSPECTOR | 54 | 24.7 |
| SETTLER | 58 | 23.9 |
| MAYOR | 62 | 22.8 |
| TRADER | 16 | 12.5 |
| CAPTAIN | 22 | 11.4 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| GUILD_HALL | 52 | 63.1 | 17.6 | 12.8 |
| CITY_HALL | 11 | 54.5 | 23.9 | 15.0 |
| SMALL_INDIGO_PLANT | 320 | 25.0 | 0.0 | 2.8 |
| FORTRESS | 42 | 44.0 | 22.1 | 13.1 |
| COFFEE_ROASTER | 164 | 34.0 | 15.5 | 9.1 |
| RESIDENCE | 10 | 40.0 | 24.5 | 12.7 |
| FACTORY | 84 | 36.3 | 21.0 | 12.5 |
| UNIVERSITY | 5 | 40.0 | 24.8 | 16.8 |
| HOSPICE | 140 | 28.1 | 22.6 | 11.6 |
| SMALL_MARKET | 160 | 27.4 | 22.6 | 1.2 |
| LARGE_WAREHOUSE | 7 | 28.6 | 24.9 | 14.3 |
| CUSTOMS_HOUSE | 9 | 27.8 | 24.9 | 15.2 |
| TOBACCO_STORAGE | 233 | 24.9 | 25.3 | 8.5 |
| LARGE_MARKET | 73 | 24.7 | 25.1 | 5.3 |
| HARBOR | 31 | 24.2 | 25.1 | 14.1 |
| LARGE_SUGAR_MILL | 158 | 24.4 | 25.6 | 5.0 |
| OFFICE | 53 | 23.3 | 25.3 | 14.7 |
| SMALL_SUGAR_MILL | 160 | 23.4 | 26.6 | 4.5 |
| CONSTRUCTION_HUT | 77 | 22.5 | 25.8 | 7.2 |
| WHARF | 31 | 21.0 | 25.4 | 13.8 |
| SMALL_WAREHOUSE | 144 | 22.0 | 27.5 | 9.0 |
| LARGE_INDIGO_PLANT | 160 | 22.2 | 27.8 | 6.3 |
| HACIENDA | 149 | 21.6 | 28.0 | 6.0 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 159 | 27.6 |
| SMALL_INDIGO_PLANT | 122 | 19.5 |
| LARGE_SUGAR_MILL | 19 | 36.0 |
| LARGE_MARKET | 12 | 25.0 |
| COFFEE_ROASTER | 6 | 25.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 72 | 19.9 |
| QUARRY | 66 | 24.7 |
| TOBACCO | 63 | 29.1 |
| COFFEE | 56 | 22.0 |
| SUGAR | 33 | 32.8 |
| INDIGO | 30 | 26.1 |

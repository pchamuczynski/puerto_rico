# Self-play results: 80 games, 4 players

- average length: 15.4 rounds, 757 s per game
- game ended by: end of workers 66, end of export points 8, end of building spaces 6
- average winning score: 39.3
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 80 | 8.5 | 31.6 |
| v50 | 80 | 30.4 | 35.2 |
| v51 | 80 | 41.7 | 36.0 |
| v52 | 80 | 19.4 | 33.9 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 26.2 | 33.5 |
| 1 | 30.4 | 34.1 |
| 2 | 23.5 | 34.4 |
| 3 | 19.8 | 34.6 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 38.99 | 32.46 |
| VP from shipping | 19.24 | 18.73 |
| VP from buildings | 15.52 | 12.59 |
| large building bonus VP | 4.23 | 1.14 |
| doubloons left | 1.92 | 2.15 |
| buildings | 7.61 | 6.93 |
| large buildings | 0.76 | 0.25 |
| plantations | 8.75 | 9.02 |
| quarries | 0.48 | 0.46 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 73 | 37.0 | 35.6 |
| balanced | 103 | 25.2 | 32.4 |
| shipper (>60% shipping) | 144 | 18.8 | 34.7 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 223 | 15.2 |
| 1 | 75 | 42.7 |
| 2 | 19 | 57.9 |
| 3+ | 3 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.77 / 0.91 | 0.98 / 0.92 | 0.85 / 0.78 | 2.60 / 2.61 |
| CAPTAIN | 0.54 / 0.62 | 0.93 / 1.10 | 0.82 / 1.05 | 2.29 / 2.77 |
| CRAFTSMAN | 0.76 / 0.74 | 0.77 / 0.82 | 0.51 / 0.44 | 2.05 / 2.00 |
| MAYOR | 0.90 / 0.83 | 0.89 / 0.87 | 0.73 / 0.64 | 2.52 / 2.35 |
| PROSPECTOR | 0.79 / 0.71 | 0.80 / 0.76 | 0.37 / 0.36 | 1.95 / 1.83 |
| SETTLER | 0.65 / 0.70 | 0.55 / 0.74 | 0.39 / 0.50 | 1.60 / 1.94 |
| TRADER | 0.58 / 0.48 | 1.08 / 0.79 | 0.76 / 0.67 | 2.43 / 1.94 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| SETTLER | 62 | 30.6 |
| MAYOR | 64 | 25.8 |
| CRAFTSMAN | 43 | 25.2 |
| BUILDER | 58 | 25.0 |
| PROSPECTOR | 63 | 24.3 |
| TRADER | 14 | 20.2 |
| CAPTAIN | 16 | 6.2 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| GUILD_HALL | 45 | 56.7 | 19.8 | 12.0 |
| FORTRESS | 44 | 48.9 | 21.2 | 12.3 |
| CITY_HALL | 12 | 50.0 | 24.0 | 13.8 |
| CUSTOMS_HOUSE | 8 | 50.0 | 24.4 | 14.4 |
| WHARF | 29 | 46.6 | 22.9 | 13.1 |
| RESIDENCE | 13 | 46.2 | 24.1 | 13.3 |
| LARGE_WAREHOUSE | 8 | 43.8 | 24.5 | 12.2 |
| TOBACCO_STORAGE | 234 | 28.6 | 15.1 | 8.1 |
| FACTORY | 59 | 32.5 | 23.3 | 13.1 |
| COFFEE_ROASTER | 147 | 29.4 | 21.3 | 9.3 |
| LARGE_MARKET | 95 | 29.8 | 23.0 | 4.6 |
| SMALL_WAREHOUSE | 153 | 27.2 | 23.0 | 8.9 |
| SMALL_MARKET | 160 | 26.0 | 24.0 | 1.3 |
| OFFICE | 57 | 23.7 | 25.3 | 14.4 |
| SMALL_SUGAR_MILL | 160 | 23.9 | 26.1 | 4.8 |
| HARBOR | 31 | 22.6 | 25.3 | 12.9 |
| CONSTRUCTION_HUT | 67 | 21.6 | 25.9 | 7.6 |
| HOSPICE | 153 | 22.4 | 27.3 | 11.0 |
| LARGE_INDIGO_PLANT | 160 | 22.4 | 27.6 | 5.9 |
| LARGE_SUGAR_MILL | 160 | 21.1 | 28.9 | 4.9 |
| HACIENDA | 159 | 20.3 | 29.6 | 7.5 |
| UNIVERSITY | 1 | 0.0 | 25.1 | 16.0 |
| SMALL_INDIGO_PLANT | 319 | 24.8 | 100.0 | 2.8 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 157 | 25.9 |
| SMALL_INDIGO_PLANT | 117 | 20.5 |
| LARGE_SUGAR_MILL | 21 | 33.3 |
| LARGE_MARKET | 12 | 41.7 |
| COFFEE_ROASTER | 7 | 33.3 |
| TOBACCO_STORAGE | 6 | 16.7 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 78 | 26.9 |
| CORN | 63 | 27.0 |
| TOBACCO | 62 | 23.9 |
| INDIGO | 44 | 17.0 |
| COFFEE | 39 | 20.9 |
| SUGAR | 34 | 33.8 |

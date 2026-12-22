# Self-play results: 50 games, 4 players

- average length: 16.2 rounds, 732 s per game
- game ended by: end of workers 38, end of export points 10, end of building spaces 2
- average winning score: 42.1
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v15 | 50 | 21.7 | 36.0 |
| v16 | 50 | 28.7 | 37.5 |
| v18 | 50 | 22.0 | 36.2 |
| v19 | 50 | 27.7 | 37.5 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 16.7 | 36.2 |
| 1 | 21.7 | 35.5 |
| 2 | 27.7 | 37.5 |
| 3 | 34.0 | 38.0 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 41.48 | 34.98 |
| VP from shipping | 19.89 | 20.49 |
| VP from buildings | 15.70 | 12.77 |
| large building bonus VP | 5.89 | 1.72 |
| doubloons left | 3.09 | 2.69 |
| buildings | 7.62 | 6.98 |
| large buildings | 1.05 | 0.35 |
| plantations | 8.88 | 9.24 |
| quarries | 0.30 | 0.27 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 49 | 45.9 | 40.9 |
| balanced | 62 | 30.9 | 36.2 |
| shipper (>60% shipping) | 89 | 9.4 | 35.0 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 115 | 8.7 |
| 1 | 63 | 41.3 |
| 2 | 20 | 60.0 |
| 3+ | 2 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 1.02 / 0.85 | 0.91 / 0.92 | 0.95 / 0.69 | 2.88 / 2.46 |
| CAPTAIN | 0.50 / 0.68 | 1.04 / 0.96 | 0.82 / 1.04 | 2.36 / 2.68 |
| CRAFTSMAN | 0.79 / 0.90 | 0.71 / 0.94 | 0.45 / 0.71 | 1.95 / 2.55 |
| MAYOR | 0.91 / 0.73 | 0.93 / 0.78 | 0.86 / 0.67 | 2.70 / 2.18 |
| PROSPECTOR | 0.59 / 0.88 | 0.86 / 0.85 | 0.50 / 0.76 | 1.95 / 2.49 |
| SETTLER | 0.57 / 0.48 | 0.55 / 0.75 | 0.54 / 0.61 | 1.66 / 1.84 |
| TRADER | 0.62 / 0.48 | 1.00 / 0.81 | 1.07 / 0.67 | 2.70 / 1.96 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| BUILDER | 43 | 32.2 |
| MAYOR | 41 | 31.7 |
| SETTLER | 17 | 29.4 |
| CRAFTSMAN | 32 | 29.2 |
| TRADER | 6 | 25.0 |
| PROSPECTOR | 48 | 13.2 |
| CAPTAIN | 13 | 7.7 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| FORTRESS | 35 | 62.9 | 17.0 | 13.2 |
| CITY_HALL | 14 | 64.3 | 22.0 | 15.1 |
| GUILD_HALL | 36 | 50.0 | 19.5 | 13.2 |
| OFFICE | 14 | 50.0 | 23.1 | 16.0 |
| LARGE_WAREHOUSE | 2 | 50.0 | 24.7 | 10.5 |
| WHARF | 12 | 37.5 | 24.2 | 14.2 |
| SMALL_MARKET | 100 | 30.8 | 19.2 | 1.2 |
| HARBOR | 10 | 33.3 | 24.6 | 13.6 |
| CUSTOMS_HOUSE | 9 | 33.3 | 24.6 | 15.8 |
| LARGE_MARKET | 43 | 31.4 | 23.2 | 11.4 |
| TOBACCO_STORAGE | 138 | 27.3 | 19.9 | 8.6 |
| FACTORY | 32 | 27.6 | 24.5 | 14.3 |
| RESIDENCE | 15 | 26.7 | 24.9 | 14.2 |
| SMALL_WAREHOUSE | 96 | 25.3 | 24.7 | 8.0 |
| COFFEE_ROASTER | 121 | 24.8 | 25.3 | 10.1 |
| CONSTRUCTION_HUT | 86 | 24.6 | 25.3 | 10.0 |
| SMALL_SUGAR_MILL | 100 | 22.8 | 27.2 | 3.6 |
| LARGE_SUGAR_MILL | 98 | 20.7 | 29.1 | 5.8 |
| HACIENDA | 97 | 20.4 | 29.3 | 6.3 |
| HOSPICE | 76 | 19.5 | 28.4 | 11.1 |
| LARGE_INDIGO_PLANT | 100 | 18.2 | 31.8 | 1.3 |
| SMALL_INDIGO_PLANT | 198 | 24.2 | 100.0 | 4.2 |

## First building bought

| building | player-games | win % |
|---|---|---|
| LARGE_INDIGO_PLANT | 92 | 18.1 |
| SMALL_MARKET | 90 | 29.8 |
| LARGE_SUGAR_MILL | 12 | 41.7 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 42 | 26.2 |
| SUGAR | 40 | 32.5 |
| COFFEE | 34 | 19.1 |
| QUARRY | 33 | 23.7 |
| INDIGO | 32 | 11.5 |
| TOBACCO | 19 | 42.1 |

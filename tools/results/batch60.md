# Self-play results: 80 games, 4 players

- average length: 15.3 rounds, 596 s per game
- game ended by: end of workers 60, end of export points 20
- average winning score: 41.6
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v59 | 80 | 33.1 | 38.0 |
| v61 | 80 | 13.8 | 36.4 |
| v62 | 80 | 34.4 | 37.8 |
| v63 | 80 | 18.8 | 36.4 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 21.2 | 36.5 |
| 1 | 27.5 | 37.1 |
| 2 | 32.5 | 38.0 |
| 3 | 18.8 | 36.9 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 41.34 | 35.44 |
| VP from shipping | 21.40 | 21.29 |
| VP from buildings | 15.77 | 12.67 |
| large building bonus VP | 4.18 | 1.48 |
| doubloons left | 2.37 | 2.31 |
| buildings | 7.69 | 6.99 |
| large buildings | 0.70 | 0.28 |
| plantations | 9.09 | 9.11 |
| quarries | 0.33 | 0.37 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 66 | 37.9 | 39.2 |
| balanced | 93 | 32.3 | 36.2 |
| shipper (>60% shipping) | 161 | 15.5 | 36.8 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 210 | 15.0 |
| 1 | 92 | 40.8 |
| 2 | 18 | 61.1 |
| 3+ | 0 | 0.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.89 / 0.96 | 0.85 / 0.93 | 0.71 / 0.78 | 2.45 / 2.66 |
| CAPTAIN | 0.62 / 0.59 | 0.79 / 1.31 | 0.81 / 1.07 | 2.22 / 2.97 |
| CRAFTSMAN | 0.76 / 0.81 | 0.84 / 0.81 | 0.58 / 0.48 | 2.18 / 2.10 |
| MAYOR | 0.93 / 0.88 | 0.99 / 0.89 | 0.80 / 0.58 | 2.73 / 2.34 |
| PROSPECTOR | 0.79 / 0.63 | 0.77 / 0.72 | 0.37 / 0.35 | 1.93 / 1.70 |
| SETTLER | 0.53 / 0.67 | 0.69 / 0.72 | 0.34 / 0.47 | 1.56 / 1.86 |
| TRADER | 0.48 / 0.46 | 1.08 / 0.64 | 0.74 / 0.61 | 2.30 / 1.71 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| MAYOR | 75 | 32.0 |
| PROSPECTOR | 45 | 30.0 |
| CRAFTSMAN | 59 | 23.7 |
| SETTLER | 51 | 22.5 |
| BUILDER | 72 | 20.8 |
| CAPTAIN | 17 | 11.8 |
| TRADER | 1 | 0.0 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| GUILD_HALL | 51 | 61.8 | 18.0 | 12.4 |
| RESIDENCE | 12 | 50.0 | 24.0 | 13.5 |
| WHARF | 30 | 48.3 | 22.6 | 12.9 |
| TOBACCO_STORAGE | 234 | 29.5 | 12.8 | 8.8 |
| COFFEE_ROASTER | 155 | 33.5 | 17.0 | 9.1 |
| CITY_HALL | 11 | 40.9 | 24.4 | 13.9 |
| HARBOR | 34 | 39.7 | 23.3 | 12.9 |
| FACTORY | 61 | 36.1 | 22.4 | 12.8 |
| CUSTOMS_HOUSE | 10 | 35.0 | 24.7 | 15.2 |
| FORTRESS | 44 | 31.8 | 23.9 | 12.9 |
| HACIENDA | 160 | 26.9 | 23.1 | 5.1 |
| LARGE_MARKET | 85 | 25.9 | 24.7 | 5.0 |
| SMALL_MARKET | 160 | 25.3 | 24.7 | 1.1 |
| SMALL_WAREHOUSE | 153 | 24.8 | 25.1 | 8.5 |
| LARGE_WAREHOUSE | 9 | 22.2 | 25.1 | 12.1 |
| SMALL_SUGAR_MILL | 160 | 23.4 | 26.6 | 3.3 |
| OFFICE | 56 | 20.5 | 25.9 | 14.7 |
| LARGE_INDIGO_PLANT | 160 | 22.2 | 27.8 | 6.2 |
| LARGE_SUGAR_MILL | 160 | 21.6 | 28.4 | 5.9 |
| HOSPICE | 144 | 20.5 | 28.7 | 11.4 |
| SMALL_INDIGO_PLANT | 317 | 24.9 | 33.3 | 2.1 |
| CONSTRUCTION_HUT | 90 | 12.8 | 29.8 | 6.3 |
| UNIVERSITY | 5 | 0.0 | 25.4 | 15.8 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 160 | 25.3 |
| SMALL_INDIGO_PLANT | 142 | 24.3 |
| LARGE_MARKET | 8 | 18.8 |
| SMALL_SUGAR_MILL | 5 | 50.0 |
| LARGE_SUGAR_MILL | 5 | 20.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 84 | 20.8 |
| COFFEE | 71 | 31.7 |
| QUARRY | 59 | 21.2 |
| SUGAR | 52 | 24.0 |
| INDIGO | 37 | 33.8 |
| TOBACCO | 17 | 14.7 |

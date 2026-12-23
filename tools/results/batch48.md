# Self-play results: 80 games, 4 players

- average length: 15.7 rounds, 910 s per game
- game ended by: end of workers 74, end of export points 5, end of building spaces 1
- average winning score: 38.7
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v29 | 80 | 28.1 | 33.8 |
| v40 | 80 | 21.2 | 33.0 |
| v42 | 80 | 30.0 | 33.6 |
| v43 | 80 | 20.6 | 33.6 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 21.2 | 32.7 |
| 1 | 26.9 | 33.6 |
| 2 | 19.4 | 33.5 |
| 3 | 32.5 | 34.3 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 38.62 | 31.42 |
| VP from shipping | 18.47 | 17.64 |
| VP from buildings | 15.34 | 12.58 |
| large building bonus VP | 4.81 | 1.20 |
| doubloons left | 2.63 | 2.31 |
| buildings | 7.60 | 6.86 |
| large buildings | 0.81 | 0.24 |
| plantations | 9.10 | 9.26 |
| quarries | 0.58 | 0.43 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 77 | 42.9 | 35.2 |
| balanced | 132 | 22.3 | 33.0 |
| shipper (>60% shipping) | 111 | 15.8 | 33.0 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 211 | 14.2 |
| 1 | 90 | 40.6 |
| 2 | 17 | 70.6 |
| 3+ | 2 | 75.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 1.00 / 0.85 | 0.85 / 0.96 | 0.68 / 0.89 | 2.53 / 2.70 |
| CAPTAIN | 0.55 / 0.58 | 0.86 / 1.10 | 0.89 / 1.00 | 2.30 / 2.68 |
| CRAFTSMAN | 0.73 / 0.74 | 0.91 / 0.76 | 0.55 / 0.41 | 2.19 / 1.92 |
| MAYOR | 0.82 / 0.85 | 1.15 / 0.77 | 0.68 / 0.76 | 2.65 / 2.37 |
| PROSPECTOR | 0.61 / 0.78 | 0.86 / 0.85 | 0.45 / 0.42 | 1.92 / 2.04 |
| SETTLER | 0.73 / 0.66 | 0.52 / 0.75 | 0.56 / 0.54 | 1.81 / 1.96 |
| TRADER | 0.56 / 0.54 | 0.85 / 0.81 | 0.95 / 0.69 | 2.35 / 2.04 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| TRADER | 15 | 36.7 |
| SETTLER | 49 | 30.6 |
| BUILDER | 55 | 30.0 |
| MAYOR | 64 | 24.2 |
| PROSPECTOR | 65 | 21.5 |
| CRAFTSMAN | 44 | 20.5 |
| CAPTAIN | 28 | 16.1 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| FORTRESS | 45 | 55.6 | 20.0 | 13.5 |
| GUILD_HALL | 50 | 54.0 | 19.6 | 12.5 |
| CITY_HALL | 11 | 50.0 | 24.1 | 14.3 |
| RESIDENCE | 13 | 38.5 | 24.4 | 13.7 |
| WHARF | 24 | 33.3 | 24.3 | 13.4 |
| OFFICE | 60 | 31.7 | 23.5 | 14.8 |
| FACTORY | 59 | 31.4 | 23.6 | 13.3 |
| SMALL_MARKET | 160 | 27.5 | 22.5 | 1.3 |
| SMALL_WAREHOUSE | 143 | 27.6 | 22.9 | 9.3 |
| LARGE_MARKET | 87 | 28.2 | 23.8 | 4.7 |
| HARBOR | 30 | 28.3 | 24.7 | 13.7 |
| TOBACCO_STORAGE | 232 | 25.6 | 23.3 | 8.4 |
| LARGE_INDIGO_PLANT | 160 | 25.6 | 24.4 | 6.1 |
| COFFEE_ROASTER | 161 | 25.2 | 24.8 | 9.7 |
| LARGE_WAREHOUSE | 8 | 25.0 | 25.0 | 13.1 |
| LARGE_SUGAR_MILL | 159 | 24.8 | 25.2 | 5.0 |
| HACIENDA | 155 | 24.5 | 25.5 | 6.9 |
| CUSTOMS_HOUSE | 11 | 22.7 | 25.1 | 14.3 |
| CONSTRUCTION_HUT | 78 | 22.4 | 25.8 | 7.3 |
| HOSPICE | 140 | 22.5 | 26.9 | 11.0 |
| SMALL_SUGAR_MILL | 159 | 21.7 | 28.3 | 4.3 |
| UNIVERSITY | 1 | 0.0 | 25.1 | 15.0 |
| SMALL_INDIGO_PLANT | 319 | 24.8 | 100.0 | 2.9 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 160 | 27.5 |
| SMALL_INDIGO_PLANT | 111 | 22.5 |
| LARGE_SUGAR_MILL | 25 | 26.0 |
| LARGE_MARKET | 18 | 19.4 |
| TOBACCO_STORAGE | 5 | 20.0 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| CORN | 76 | 15.1 |
| QUARRY | 70 | 34.3 |
| COFFEE | 52 | 23.1 |
| SUGAR | 44 | 26.1 |
| TOBACCO | 40 | 35.0 |
| INDIGO | 38 | 18.4 |

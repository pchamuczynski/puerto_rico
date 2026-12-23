# Self-play results: 50 games, 4 players

- average length: 15.4 rounds, 836 s per game
- game ended by: end of workers 42, end of export points 7, end of building spaces 1
- average winning score: 38.4
- a fair share of wins is 25%

## By heuristics version

| version | player-games | win % | avg score |
|---|---|---|---|
| v16 | 100 | 26.5 | 33.0 |
| v29 | 100 | 23.5 | 33.7 |

## By seat (seat 0 is the first governor)

| seat | win % | avg score |
|---|---|---|
| 0 | 26.0 | 33.7 |
| 1 | 18.0 | 33.3 |
| 2 | 27.0 | 33.2 |
| 3 | 29.0 | 33.1 |

## Winners vs the rest

|  | winners | others |
|---|---|---|
| final score | 38.39 | 31.62 |
| VP from shipping | 19.33 | 17.95 |
| VP from buildings | 15.14 | 12.61 |
| large building bonus VP | 3.92 | 1.06 |
| doubloons left | 2.63 | 2.42 |
| buildings | 7.57 | 7.03 |
| large buildings | 0.75 | 0.26 |
| plantations | 8.69 | 9.16 |
| quarries | 0.43 | 0.46 |

## Strategy by share of score from shipping

| style | player-games | win % | avg score |
|---|---|---|---|
| builder (<45% shipping) | 46 | 37.0 | 33.5 |
| balanced | 74 | 26.4 | 33.1 |
| shipper (>60% shipping) | 80 | 16.9 | 33.5 |

## Large buildings owned

| large buildings | player-games | win % |
|---|---|---|
| 0 | 132 | 13.6 |
| 1 | 61 | 44.3 |
| 2 | 6 | 66.7 |
| 3+ | 1 | 100.0 |

## Role choices per game (winners / others)

| role | rounds 1-5 | rounds 6-11 | rounds 12+ | all |
|---|---|---|---|---|
| BUILDER | 0.86 / 1.00 | 0.73 / 0.99 | 0.75 / 0.70 | 2.33 / 2.70 |
| CAPTAIN | 0.57 / 0.59 | 1.10 / 1.00 | 0.78 / 0.89 | 2.45 / 2.48 |
| CRAFTSMAN | 0.78 / 0.82 | 0.67 / 0.90 | 0.61 / 0.50 | 2.06 / 2.21 |
| MAYOR | 0.86 / 0.74 | 1.04 / 0.76 | 0.69 / 0.64 | 2.59 / 2.15 |
| PROSPECTOR | 0.69 / 0.79 | 0.76 / 0.85 | 0.49 / 0.50 | 1.94 / 2.13 |
| SETTLER | 0.69 / 0.60 | 0.75 / 0.73 | 0.35 / 0.54 | 1.78 / 1.87 |
| TRADER | 0.55 / 0.46 | 0.96 / 0.77 | 0.76 / 0.65 | 2.27 / 1.88 |

## First role of the game

| role | player-games | win % |
|---|---|---|
| TRADER | 3 | 33.3 |
| CRAFTSMAN | 26 | 30.8 |
| SETTLER | 30 | 28.3 |
| MAYOR | 38 | 26.3 |
| PROSPECTOR | 44 | 22.7 |
| BUILDER | 45 | 22.2 |
| CAPTAIN | 14 | 17.9 |

## Owning a building

| building | owned (player-games) | win % with | win % without | avg round built |
|---|---|---|---|---|
| LARGE_WAREHOUSE | 2 | 100.0 | 24.2 | 10.5 |
| GUILD_HALL | 32 | 62.5 | 17.9 | 12.8 |
| CITY_HALL | 5 | 60.0 | 24.1 | 14.4 |
| WHARF | 19 | 44.7 | 22.9 | 13.6 |
| FORTRESS | 25 | 40.0 | 22.9 | 13.6 |
| RESIDENCE | 8 | 37.5 | 24.5 | 14.5 |
| COFFEE_ROASTER | 102 | 31.4 | 18.4 | 10.0 |
| CUSTOMS_HOUSE | 6 | 33.3 | 24.7 | 16.3 |
| FACTORY | 31 | 30.6 | 24.0 | 13.4 |
| SMALL_WAREHOUSE | 97 | 28.4 | 21.8 | 8.1 |
| HOSPICE | 90 | 28.3 | 22.3 | 11.2 |
| TOBACCO_STORAGE | 145 | 25.9 | 22.7 | 8.7 |
| LARGE_MARKET | 49 | 26.5 | 24.5 | 7.9 |
| SMALL_SUGAR_MILL | 100 | 25.5 | 24.5 | 3.8 |
| SMALL_MARKET | 100 | 25.5 | 24.5 | 1.1 |
| OFFICE | 20 | 22.5 | 25.3 | 14.0 |
| LARGE_SUGAR_MILL | 99 | 20.7 | 29.2 | 5.9 |
| CONSTRUCTION_HUT | 88 | 19.9 | 29.0 | 9.0 |
| HARBOR | 18 | 16.7 | 25.8 | 13.7 |
| LARGE_INDIGO_PLANT | 100 | 19.5 | 30.5 | 2.9 |
| HACIENDA | 98 | 19.4 | 30.4 | 5.9 |
| SMALL_INDIGO_PLANT | 199 | 24.6 | 100.0 | 2.9 |

## First building bought

| building | player-games | win % |
|---|---|---|
| SMALL_MARKET | 99 | 25.8 |
| SMALL_INDIGO_PLANT | 47 | 25.5 |
| LARGE_INDIGO_PLANT | 45 | 23.3 |
| LARGE_MARKET | 6 | 16.7 |

## First plantation taken

| plantation | player-games | win % |
|---|---|---|
| QUARRY | 47 | 24.5 |
| INDIGO | 45 | 26.7 |
| CORN | 39 | 21.8 |
| COFFEE | 32 | 21.9 |
| SUGAR | 20 | 40.0 |
| TOBACCO | 17 | 17.6 |

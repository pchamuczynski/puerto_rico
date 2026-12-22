# League: 50 games, reference v16

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v27 | 50 | 30.3 +-6.3 | 36.06 | 50 | +14.0 +-9.2 | +1.5 | +2.40 +-0.79 |
| v21 | 50 | 29.7 +-6.2 | 34.86 | 50 | +13.3 +-9.1 | +1.5 | +1.20 +-1.00 |
| v25 | 50 | 23.7 +-5.6 | 36.08 | 50 | +7.3 +-8.3 | +0.9 | +2.42 +-0.90 |
| v16 | 50 | 16.3 +-5.0 | 33.66 | | | | |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v21 | 26 | 26.9 +-8.4 | 32.38 | 13 | +3.8 +-16.5 | +0.2 | -1.62 +-1.47 |
| v27 | 24 | 23.6 +-8.4 | 37.00 | 12 | -12.5 +-15.2 | -0.8 | +1.08 +-1.82 |
| v25 | 25 | 19.3 +-7.6 | 36.12 | | | | |
| v16 | 25 | 18.0 +-7.6 | 33.56 | | | | |

## Seats that start with corn

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v27 | 26 | 36.5 +-9.4 | 35.19 | 13 | +15.4 +-19.1 | +0.8 | +2.92 +-1.82 |
| v21 | 24 | 32.6 +-9.3 | 37.54 | 12 | +13.9 +-17.1 | +0.8 | +0.83 +-1.43 |
| v25 | 25 | 28.0 +-8.2 | 36.04 | | | | |
| v16 | 25 | 14.7 +-6.7 | 33.76 | | | | |
# Rule check: v21 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v21 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.30 | 0.24 | -0.7 | **dropped** |
| opening | build Large Market | bias -0.3 | 0.16 | 0.04 | -2.0 | **dropped** |
| middle | take Trader | bias +0.2 | 1.62 | 1.02 | +3.0 | **followed** |
| middle | build Wharf | bias -0.6 | 0.04 | 0.02 | -0.6 | **dropped** |
| final | take Builder | bias +0.3 | 0.68 | 0.22 | +3.9 | **followed** |
| final | take Prospector | bias -0.3 | 0.20 | 0.56 | +3.3 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.14 | +2.8 | **followed** |
| final | take Craftsman | bias -0.3 | 0.18 | 0.46 | +2.5 | **followed** |
| final | take Captain | bias +0.6 | 0.70 | 0.50 | +1.4 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.04 | 0.08 | -0.7 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v21 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias -0.2 | 0.35 | 0.80 | +3.0 | **followed** |
| opening | build Small Indigo Plant | bias +0.3 | 0.88 | 0.84 | +0.5 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.65 | 0.32 | -2.0 | **ignored** |
| opening | take Trader | bias -0.2 | 0.46 | 0.20 | -2.0 | **dropped** |
| middle | take Trader | bias +0.2 | 1.65 | 0.92 | +2.8 | **followed** |
| middle | build Large Indigo Plant | bias +0.3 | 0.42 | 0.16 | +2.1 | **dropped** |
| middle | build Large Market | bias -0.8 | 0.04 | 0.12 | +1.1 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.08 | 0.04 | -0.6 | **dropped** |
| final | take Prospector | bias -0.3 | 0.15 | 0.48 | +2.2 | **followed** |
| final | take Builder | bias +0.3 | 0.69 | 0.32 | +2.2 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +1.8 | **weak** |
| final | take Craftsman | bias -0.3 | 0.19 | 0.48 | +1.8 | **weak** |
| final | take Captain | bias +0.6 | 0.77 | 0.56 | +0.9 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.04 | 0.08 | -0.5 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v21 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.12 | 0.28 | +1.4 | **dropped** |
| opening | take Mayor | bias +0.2 | 0.83 | 0.80 | +0.2 | **weak** |
| opening | build Large Market | bias -0.3 | 0.00 | 0.00 | +0.0 | **dropped** |
| middle | take Trader | bias +0.2 | 1.58 | 1.12 | +1.5 | **weak** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.00 | +0.0 | **dropped** |
| final | take Builder | bias +0.3 | 0.67 | 0.12 | +3.5 | **followed** |
| final | take Prospector | bias -0.3 | 0.25 | 0.64 | +2.5 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.16 | +2.1 | **followed** |
| final | take Craftsman | bias -0.3 | 0.17 | 0.44 | +1.8 | **weak** |
| final | take Captain | bias +0.6 | 0.62 | 0.44 | +1.0 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.04 | 0.08 | -0.6 | **dropped** |

Summary (all groups): followed 12, weak 8, ignored 1, rare 0, indirect 0, dropped 14

# Rule check: v25 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v25 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Factory | bias +1 | 0.18 | 0.02 | +2.7 | **followed** |
| middle | build Small Sugar Mill | bias -1 | 0.12 | 0.24 | +1.6 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.82 | 1.02 | +1.2 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.22 | 0.32 | +1.1 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.16 | 0.44 | +3.0 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.06 | 0.24 | +2.6 | **followed** |
| final | build Large Market | bias -0.8 | 0.00 | 0.10 | +2.3 | **followed** |
| final | build Tobacco Storage | bias -0.7 | 0.10 | 0.16 | +0.9 | **weak** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v25 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Large Sugar Mill | bias -2.5 | 0.20 | 0.44 | +1.8 | **weak** |
| middle | build Factory | bias +1 | 0.20 | 0.04 | +1.8 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.16 | 0.20 | +0.4 | **weak** |
| middle | plant Sugar | bias -0.5 | 1.00 | 1.04 | +0.2 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.16 | 0.40 | +1.9 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.08 | 0.20 | +1.2 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.04 | +1.0 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.08 | 0.16 | +0.9 | **weak** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v25 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.76 | +8.7 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.80 | 2.16 | +2.1 | **followed** |
| middle | build Factory | bias +1 | 0.16 | 0.00 | +2.1 | **followed** |
| middle | build Small Sugar Mill | bias -1 | 0.08 | 0.28 | +1.9 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.64 | 1.00 | +1.7 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.24 | 0.20 | -0.3 | **ignored** |
| final | build Coffee Roaster | bias -1 | 0.04 | 0.28 | +2.4 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.16 | 0.48 | +2.3 | **followed** |
| final | build Large Market | bias -0.8 | 0.00 | 0.16 | +2.1 | **followed** |
| final | build Tobacco Storage | bias -0.7 | 0.12 | 0.16 | +0.4 | **weak** |

Summary (all groups): followed 10, weak 15, ignored 1, rare 0, indirect 0, dropped 0

# Rule check: v27 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v27 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.52 | 0.24 | -2.6 | **dropped** |
| middle | build Factory | bias +1 | 0.18 | 0.02 | +2.7 | **followed** |
| middle | plant Sugar | bias -0.5 | 0.76 | 1.02 | +1.8 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.22 | 0.32 | +1.1 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.18 | 0.24 | +0.7 | **weak** |
| middle | take Trader | bias -0.2 | 1.20 | 1.02 | -0.9 | **dropped** |
| final | take Prospector | bias -0.3 | 0.10 | 0.56 | +5.0 | **followed** |
| final | take Builder | bias +0.3 | 0.58 | 0.22 | +2.9 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.14 | +2.8 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.20 | 0.44 | +2.5 | **followed** |
| final | build Large Market | bias -0.8 | 0.00 | 0.10 | +2.3 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.10 | 0.24 | +1.9 | **weak** |
| final | take Captain | bias +0.6 | 0.72 | 0.50 | +1.5 | **weak** |
| final | take Craftsman | bias -0.3 | 0.30 | 0.46 | +1.3 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.10 | 0.16 | +0.9 | **weak** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v27 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias +0.2 | 0.83 | 0.80 | +0.2 | **dropped** |
| opening | take Trader | bias -0.2 | 0.75 | 0.20 | -3.4 | **dropped** |
| middle | build Factory | bias +1 | 0.29 | 0.04 | +2.4 | **followed** |
| middle | build Large Sugar Mill | bias -2.5 | 0.17 | 0.44 | +2.1 | **followed** |
| middle | plant Sugar | bias -0.5 | 0.67 | 1.04 | +1.8 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.21 | 0.20 | -0.1 | **ignored** |
| middle | take Trader | bias -0.2 | 1.00 | 0.92 | -0.3 | **dropped** |
| final | take Prospector | bias -0.3 | 0.08 | 0.48 | +3.0 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.17 | 0.40 | +1.8 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +1.8 | **weak** |
| final | take Captain | bias +0.6 | 0.88 | 0.56 | +1.3 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.08 | 0.20 | +1.2 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.04 | +1.0 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.08 | 0.16 | +0.8 | **weak** |
| final | take Builder | bias +0.3 | 0.42 | 0.32 | +0.7 | **weak** |
| final | take Craftsman | bias -0.3 | 0.46 | 0.48 | +0.1 | **weak** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v27 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.76 | +8.7 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.69 | 2.16 | +2.8 | **followed** |
| opening | take Trader | bias -0.2 | 0.31 | 0.28 | -0.2 | **dropped** |
| opening | take Mayor | bias -0.2 | 1.04 | 0.80 | -1.2 | **dropped** |
| middle | build Factory | bias +1 | 0.08 | 0.00 | +1.4 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.15 | 0.28 | +1.1 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.85 | 1.00 | +0.8 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.27 | 0.20 | -0.6 | **ignored** |
| middle | take Trader | bias -0.2 | 1.38 | 1.12 | -0.9 | **dropped** |
| final | take Prospector | bias -0.3 | 0.12 | 0.64 | +4.0 | **followed** |
| final | take Builder | bias +0.3 | 0.73 | 0.12 | +3.2 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.16 | +2.1 | **followed** |
| final | build Large Market | bias -0.8 | 0.00 | 0.16 | +2.1 | **followed** |
| final | take Craftsman | bias -0.3 | 0.15 | 0.44 | +1.9 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.23 | 0.48 | +1.7 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.12 | 0.28 | +1.5 | **weak** |
| final | take Captain | bias +0.6 | 0.58 | 0.44 | +0.8 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.12 | 0.16 | +0.5 | **weak** |

Summary (all groups): followed 15, weak 24, ignored 2, rare 0, indirect 0, dropped 8


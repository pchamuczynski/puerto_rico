# League: 50 games, reference v16

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v25 | 50 | 30.0 +-6.2 | 35.92 | 50 | +6.0 +-9.8 | +0.6 | +1.08 +-0.83 |
| v21 | 50 | 27.0 +-5.9 | 35.04 | 50 | +3.0 +-9.4 | +0.3 | +0.20 +-0.82 |
| v16 | 50 | 24.0 +-5.6 | 34.84 | | | | |
| v26 | 50 | 19.0 +-5.3 | 33.02 | 50 | -5.0 +-8.6 | -0.6 | -1.82 +-0.99 |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v16 | 25 | 28.0 +-8.7 | 34.28 | | | | |
| v25 | 25 | 26.0 +-8.2 | 36.08 | | | | |
| v21 | 24 | 18.8 +-7.3 | 34.04 | 12 | -20.8 +-17.9 | -1.2 | -1.50 +-1.30 |
| v26 | 26 | 7.7 +-5.3 | 32.92 | 13 | -23.1 +-12.2 | -1.9 | -0.92 +-2.04 |

## Seats that start with corn

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v21 | 26 | 34.6 +-9.1 | 35.96 | 13 | +23.1 +-19.3 | +1.2 | +0.38 +-1.13 |
| v25 | 25 | 34.0 +-9.5 | 35.76 | | | | |
| v26 | 24 | 31.2 +-8.9 | 33.12 | 12 | +4.2 +-18.9 | +0.2 | -2.75 +-2.47 |
| v16 | 25 | 20.0 +-7.1 | 35.40 | | | | |
# Rule check: v21 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v21 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.42 | 0.34 | -0.7 | **dropped** |
| opening | build Large Market | bias -0.3 | 0.18 | 0.08 | -1.5 | **dropped** |
| middle | take Trader | bias +0.2 | 1.48 | 0.94 | +2.4 | **followed** |
| middle | build Wharf | bias -0.6 | 0.02 | 0.06 | +1.0 | **dropped** |
| final | take Prospector | bias -0.3 | 0.18 | 0.52 | +3.8 | **followed** |
| final | take Captain | bias +0.6 | 1.00 | 0.50 | +3.5 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.10 | +2.3 | **followed** |
| final | take Craftsman | bias -0.3 | 0.22 | 0.44 | +2.2 | **followed** |
| final | take Builder | bias +0.3 | 0.56 | 0.34 | +2.0 | **followed** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.04 | 0.10 | -1.0 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v21 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias -0.2 | 0.46 | 0.72 | +1.3 | **weak** |
| opening | build Small Indigo Plant | bias +0.3 | 0.92 | 0.84 | +0.8 | **dropped** |
| opening | take Trader | bias -0.2 | 0.67 | 0.20 | -2.8 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.67 | 0.20 | -3.7 | **ignored** |
| middle | take Trader | bias +0.2 | 1.79 | 0.88 | +2.9 | **followed** |
| middle | build Wharf | bias -0.6 | 0.04 | 0.12 | +1.0 | **dropped** |
| middle | build Large Indigo Plant | bias +0.3 | 0.29 | 0.36 | -0.5 | **dropped** |
| middle | build Large Market | bias -0.8 | 0.12 | 0.04 | -1.1 | **dropped** |
| final | take Prospector | bias -0.3 | 0.08 | 0.56 | +4.1 | **followed** |
| final | take Captain | bias +0.6 | 1.00 | 0.44 | +3.0 | **followed** |
| final | take Builder | bias +0.3 | 0.71 | 0.36 | +2.2 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +1.8 | **weak** |
| final | take Craftsman | bias -0.3 | 0.21 | 0.36 | +1.1 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.08 | 0.12 | -0.3 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v21 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.19 | 0.48 | +2.0 | **dropped** |
| opening | take Mayor | bias +0.2 | 0.65 | 0.44 | +1.4 | **weak** |
| opening | build Large Market | bias -0.3 | 0.00 | 0.00 | +0.0 | **dropped** |
| middle | take Trader | bias +0.2 | 1.19 | 1.00 | +0.6 | **weak** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.00 | +0.0 | **dropped** |
| final | take Captain | bias +0.6 | 1.00 | 0.56 | +2.0 | **followed** |
| final | take Craftsman | bias -0.3 | 0.23 | 0.52 | +2.0 | **followed** |
| final | take Prospector | bias -0.3 | 0.27 | 0.48 | +1.6 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.08 | +1.4 | **weak** |
| final | take Builder | bias +0.3 | 0.42 | 0.32 | +0.7 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.00 | 0.08 | -1.4 | **dropped** |

Summary (all groups): followed 12, weak 8, ignored 1, rare 0, indirect 0, dropped 14

# Rule check: v25 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v25 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Small Sugar Mill | bias -1 | 0.06 | 0.18 | +1.9 | **weak** |
| middle | build Factory | bias +1 | 0.10 | 0.02 | +1.7 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.16 | 0.26 | +1.2 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.84 | 1.02 | +0.9 | **weak** |
| final | build Large Market | bias -0.8 | 0.02 | 0.08 | +1.4 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.12 | 0.18 | +0.8 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.26 | 0.32 | +0.6 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.08 | 0.08 | -0.0 | **ignored** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v25 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Factory | bias +1 | 0.08 | 0.00 | +1.4 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.08 | 0.20 | +1.2 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.88 | 1.04 | +0.5 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.24 | 0.24 | -0.0 | **ignored** |
| final | build Large Market | bias -0.8 | 0.04 | 0.08 | +0.6 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.16 | 0.16 | -0.0 | **ignored** |
| final | build a production building | production weight 1 -> 0.5 | 0.36 | 0.24 | -0.8 | **ignored** |
| final | build Tobacco Storage | bias -0.7 | 0.12 | 0.04 | -1.0 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v25 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.84 | +11.2 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.84 | 2.28 | +2.5 | **followed** |
| middle | build Large Sugar Mill | bias -2.5 | 0.08 | 0.28 | +1.9 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.04 | 0.16 | +1.4 | **weak** |
| middle | build Factory | bias +1 | 0.12 | 0.04 | +1.0 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.80 | 1.00 | +0.9 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.16 | 0.40 | +1.7 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.08 | +1.4 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.08 | 0.20 | +1.2 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.04 | 0.12 | +1.0 | **weak** |

Summary (all groups): followed 2, weak 19, ignored 5, rare 0, indirect 0, dropped 0

# Rule check: v26 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v26 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.30 | 0.34 | +0.4 | **dropped** |
| middle | take Trader | bias +0.2 | 1.68 | 0.94 | +3.8 | **followed** |
| middle | plant Sugar | bias -0.5 | 0.74 | 1.02 | +1.5 | **weak** |
| middle | build Factory | bias +1 | 0.06 | 0.02 | +1.0 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.14 | 0.18 | +0.5 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.22 | 0.26 | +0.5 | **weak** |
| final | take Craftsman | bias -0.3 | 0.16 | 0.44 | +3.0 | **followed** |
| final | take Prospector | bias -0.3 | 0.26 | 0.52 | +2.5 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.10 | +2.3 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.04 | 0.18 | +2.3 | **followed** |
| final | build Large Market | bias -0.8 | 0.00 | 0.08 | +2.1 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.16 | 0.32 | +1.7 | **weak** |
| final | take Builder | bias +0.3 | 0.44 | 0.34 | +0.9 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.04 | 0.08 | +0.8 | **weak** |
| final | take Captain | bias +0.6 | 0.60 | 0.50 | +0.8 | **weak** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v26 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias -0.2 | 0.31 | 0.72 | +1.9 | **weak** |
| opening | take Trader | bias -0.2 | 0.42 | 0.20 | -1.5 | **dropped** |
| middle | take Trader | bias +0.2 | 1.69 | 0.88 | +3.1 | **followed** |
| middle | plant Sugar | bias -0.5 | 0.73 | 1.04 | +1.2 | **weak** |
| middle | build Factory | bias +1 | 0.04 | 0.00 | +1.0 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.23 | 0.24 | +0.1 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.23 | 0.20 | -0.3 | **ignored** |
| final | take Prospector | bias -0.3 | 0.19 | 0.56 | +2.9 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +1.8 | **weak** |
| final | take Craftsman | bias -0.3 | 0.15 | 0.36 | +1.7 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.08 | +1.4 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.04 | 0.16 | +1.4 | **weak** |
| final | take Captain | bias +0.6 | 0.62 | 0.44 | +1.0 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.00 | 0.04 | +1.0 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.15 | 0.24 | +0.8 | **weak** |
| final | take Builder | bias +0.3 | 0.35 | 0.36 | -0.1 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v26 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 0.84 | +11.2 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.92 | 2.28 | +2.4 | **followed** |
| opening | take Trader | bias -0.2 | 0.17 | 0.48 | +2.0 | **dropped** |
| opening | take Mayor | bias +0.2 | 0.58 | 0.44 | +0.9 | **weak** |
| middle | take Trader | bias +0.2 | 1.67 | 1.00 | +2.3 | **followed** |
| middle | build Small Sugar Mill | bias -1 | 0.04 | 0.16 | +1.4 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.75 | 1.00 | +1.0 | **weak** |
| middle | build Factory | bias +1 | 0.08 | 0.04 | +0.6 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.21 | 0.28 | +0.6 | **weak** |
| final | take Craftsman | bias -0.3 | 0.17 | 0.52 | +2.5 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.04 | 0.20 | +1.7 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.17 | 0.40 | +1.5 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.08 | +1.4 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.08 | +1.4 | **weak** |
| final | take Builder | bias +0.3 | 0.54 | 0.32 | +1.3 | **weak** |
| final | take Prospector | bias -0.3 | 0.33 | 0.48 | +0.9 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.08 | 0.12 | +0.4 | **weak** |
| final | take Captain | bias +0.6 | 0.58 | 0.56 | +0.1 | **weak** |

Summary (all groups): followed 12, weak 32, ignored 2, rare 0, indirect 0, dropped 3


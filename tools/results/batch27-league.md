# League: 50 games, reference v16

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v25 | 50 | 28.7 +-6.1 | 35.86 | 50 | +6.0 +-9.3 | +0.6 | +1.10 +-1.00 |
| v21 | 50 | 27.0 +-6.1 | 35.64 | 50 | +4.3 +-9.3 | +0.5 | +0.88 +-0.86 |
| v16 | 50 | 22.7 +-5.4 | 34.76 | | | | |
| v23 | 50 | 21.7 +-5.5 | 34.34 | 50 | -1.0 +-8.6 | -0.1 | -0.42 +-1.08 |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v21 | 26 | 34.6 +-9.1 | 36.23 | 13 | +30.8 +-14.5 | +2.1 | +4.46 +-1.68 |
| v25 | 24 | 25.0 +-9.0 | 36.83 | 12 | -37.5 +-12.5 | -3.0 | -4.25 +-1.58 |
| v16 | 25 | 20.0 +-7.1 | 33.52 | | | | |
| v23 | 25 | 13.3 +-6.7 | 34.36 | | | | |

## Seats that start with corn

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v25 | 26 | 32.1 +-8.3 | 34.96 | 13 | -3.8 +-20.0 | -0.2 | -0.62 +-1.55 |
| v23 | 25 | 30.0 +-8.7 | 34.32 | | | | |
| v16 | 25 | 25.3 +-8.2 | 36.00 | | | | |
| v21 | 24 | 18.8 +-7.9 | 35.00 | 12 | -8.3 +-14.9 | -0.6 | -1.33 +-1.55 |
# Rule check: v21 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v21 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Market | bias -0.3 | 0.10 | 0.06 | -0.7 | **dropped** |
| opening | take Trader | bias -0.2 | 0.56 | 0.24 | -3.0 | **dropped** |
| middle | take Trader | bias +0.2 | 1.44 | 1.26 | +0.9 | **weak** |
| middle | build Wharf | bias -0.6 | 0.06 | 0.00 | -1.8 | **dropped** |
| final | take Prospector | bias -0.3 | 0.20 | 0.44 | +2.1 | **followed** |
| final | take Builder | bias +0.3 | 0.58 | 0.40 | +1.4 | **weak** |
| final | take Captain | bias +0.6 | 0.74 | 0.56 | +1.2 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.02 | +1.0 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.06 | 0.04 | +0.5 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.30 | 0.30 | -0.0 | **ignored** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v21 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias -0.2 | 0.15 | 0.60 | +2.6 | **followed** |
| opening | build Small Indigo Plant | bias +0.3 | 0.88 | 0.76 | +1.2 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.58 | 0.32 | -1.9 | **ignored** |
| opening | take Trader | bias -0.2 | 0.65 | 0.12 | -4.2 | **dropped** |
| middle | build Large Indigo Plant | bias +0.3 | 0.27 | 0.16 | +0.9 | **dropped** |
| middle | take Trader | bias +0.2 | 1.42 | 1.20 | +0.8 | **weak** |
| middle | build Large Market | bias -0.8 | 0.15 | 0.20 | +0.4 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.04 | 0.00 | -1.0 | **dropped** |
| final | take Captain | bias +0.6 | 0.85 | 0.40 | +2.2 | **followed** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.08 | 0.00 | +1.4 | **dropped** |
| final | take Builder | bias +0.3 | 0.54 | 0.40 | +0.9 | **weak** |
| final | take Prospector | bias -0.3 | 0.23 | 0.36 | +0.8 | **weak** |
| final | take Craftsman | bias -0.3 | 0.23 | 0.28 | +0.4 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.00 | +0.0 | **rare** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v21 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Mayor | bias +0.2 | 0.71 | 0.40 | +1.9 | **weak** |
| opening | build Large Market | bias -0.3 | 0.00 | 0.00 | +0.0 | **dropped** |
| opening | take Trader | bias -0.2 | 0.46 | 0.36 | -0.6 | **dropped** |
| middle | take Trader | bias +0.2 | 1.46 | 1.32 | +0.5 | **weak** |
| middle | build Wharf | bias -0.6 | 0.08 | 0.00 | -1.4 | **dropped** |
| final | take Prospector | bias -0.3 | 0.17 | 0.52 | +2.0 | **followed** |
| final | take Builder | bias +0.3 | 0.62 | 0.40 | +1.2 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.04 | +1.0 | **weak** |
| final | take Craftsman | bias -0.3 | 0.38 | 0.32 | -0.4 | **ignored** |
| final | take Captain | bias +0.6 | 0.62 | 0.72 | -0.4 | **ignored** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.04 | 0.08 | -0.6 | **dropped** |

Summary (all groups): followed 4, weak 12, ignored 4, rare 1, indirect 0, dropped 14

# Rule check: v23 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v23 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | plant Sugar | bias -0.5 | 0.68 | 1.12 | +2.5 | **followed** |
| middle | build Large Sugar Mill | bias -2.5 | 0.22 | 0.44 | +2.4 | **followed** |
| middle | build Small Sugar Mill | bias -1 | 0.16 | 0.26 | +1.2 | **weak** |
| middle | build Factory | bias +1 | 0.06 | 0.04 | +0.5 | **weak** |
| middle | build Fortress | bias +0.8 | 0.10 | 0.08 | +0.3 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.06 | +1.8 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.08 | 0.16 | +1.2 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.24 | 0.18 | -0.7 | **ignored** |
| final | build Tobacco Storage | bias -0.7 | 0.06 | 0.02 | -1.0 | **ignored** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v23 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | plant Sugar | bias -0.5 | 0.72 | 1.04 | +1.2 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.20 | 0.32 | +1.0 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.28 | 0.32 | +0.3 | **weak** |
| middle | build Factory | bias +1 | 0.04 | 0.04 | +0.0 | **ignored** |
| middle | build Fortress | bias +0.8 | 0.16 | 0.16 | +0.0 | **ignored** |
| final | build Coffee Roaster | bias -1 | 0.04 | 0.12 | +1.0 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.04 | +1.0 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.16 | 0.12 | -0.4 | **ignored** |
| final | build Tobacco Storage | bias -0.7 | 0.08 | 0.00 | -1.4 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v23 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Large Sugar Mill | bias -2.5 | 0.24 | 0.56 | +2.4 | **followed** |
| middle | plant Sugar | bias -0.5 | 0.64 | 1.20 | +2.3 | **followed** |
| middle | build Small Sugar Mill | bias -1 | 0.04 | 0.20 | +1.8 | **weak** |
| middle | build Fortress | bias +0.8 | 0.04 | 0.00 | +1.0 | **weak** |
| middle | build Factory | bias +1 | 0.08 | 0.04 | +0.6 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.08 | +1.4 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.12 | 0.20 | +0.8 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.04 | 0.04 | -0.0 | **ignored** |
| final | build a production building | production weight 1 -> 0.5 | 0.32 | 0.24 | -0.6 | **ignored** |

Summary (all groups): followed 4, weak 15, ignored 8, rare 0, indirect 0, dropped 0

# Rule check: v25 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v25 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Large Sugar Mill | bias -2.5 | 0.12 | 0.44 | +3.8 | **followed** |
| middle | build Small Sugar Mill | bias -1 | 0.12 | 0.26 | +1.8 | **weak** |
| middle | build Factory | bias +1 | 0.14 | 0.04 | +1.8 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.98 | 1.12 | +0.7 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.06 | 0.16 | +1.6 | **weak** |
| final | build Large Market | bias -0.8 | 0.02 | 0.06 | +1.0 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.16 | 0.18 | +0.3 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.04 | 0.02 | -0.6 | **ignored** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v25 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Small Sugar Mill | bias -1 | 0.08 | 0.32 | +2.1 | **followed** |
| middle | build Factory | bias +1 | 0.21 | 0.04 | +1.8 | **weak** |
| middle | build Large Sugar Mill | bias -2.5 | 0.12 | 0.32 | +1.7 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.96 | 1.04 | +0.3 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.08 | 0.12 | +0.4 | **weak** |
| final | build Large Market | bias -0.8 | 0.04 | 0.04 | -0.0 | **ignored** |
| final | build Tobacco Storage | bias -0.7 | 0.04 | 0.00 | -1.0 | **ignored** |
| final | build a production building | production weight 1 -> 0.5 | 0.25 | 0.12 | -1.2 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v25 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 1.00 | +99.0 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.96 | 2.52 | +3.8 | **followed** |
| middle | build Large Sugar Mill | bias -2.5 | 0.12 | 0.56 | +3.7 | **followed** |
| middle | plant Sugar | bias -0.5 | 1.00 | 1.20 | +0.8 | **weak** |
| middle | build Factory | bias +1 | 0.08 | 0.04 | +0.6 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.15 | 0.20 | +0.4 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.04 | 0.20 | +1.8 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.08 | 0.24 | +1.6 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.08 | +1.4 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.04 | 0.04 | +0.0 | **weak** |

Summary (all groups): followed 5, weak 17, ignored 4, rare 0, indirect 0, dropped 0


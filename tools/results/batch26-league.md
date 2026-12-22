# League: 50 games, reference v16

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v23 | 50 | 34.0 +-6.8 | 35.08 | 50 | +14.3 +-10.1 | +1.4 | +0.38 +-1.19 |
| v21 | 50 | 29.7 +-6.4 | 35.50 | 50 | +10.0 +-9.5 | +1.1 | +0.80 +-0.96 |
| v16 | 50 | 19.7 +-5.3 | 34.70 | | | | |
| v24 | 50 | 16.7 +-5.0 | 34.56 | 50 | -3.0 +-7.9 | -0.4 | -0.14 +-0.87 |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v23 | 25 | 40.0 +-10.0 | 36.16 | | | | |
| v21 | 24 | 32.6 +-9.3 | 35.54 | 12 | +33.3 +-18.8 | +1.8 | +1.50 +-2.23 |
| v16 | 25 | 21.3 +-7.6 | 34.44 | | | | |
| v24 | 26 | 11.5 +-5.8 | 35.12 | 13 | -23.1 +-12.2 | -1.9 | -0.92 +-1.26 |

## Seats that start with corn

| version | seats | win % | avg VP | games with v16 | win % - v16 | z | VP - v16 |
|---|---|---|---|---|---|---|---|
| v23 | 25 | 28.0 +-9.2 | 34.00 | | | | |
| v21 | 26 | 26.9 +-8.9 | 35.46 | 13 | +7.7 +-17.8 | +0.4 | +0.46 +-1.92 |
| v24 | 24 | 22.2 +-8.4 | 33.96 | 12 | +4.2 +-19.9 | +0.2 | +0.50 +-1.84 |
| v16 | 25 | 18.0 +-7.6 | 34.96 | | | | |
# Rule check: v21 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v21 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Market | bias -0.3 | 0.10 | 0.14 | +0.6 | **dropped** |
| opening | take Trader | bias -0.2 | 0.34 | 0.34 | -0.0 | **dropped** |
| middle | take Trader | bias +0.2 | 1.72 | 0.84 | +4.6 | **followed** |
| middle | build Wharf | bias -0.6 | 0.08 | 0.04 | -0.8 | **dropped** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.14 | +2.8 | **followed** |
| final | take Builder | bias +0.3 | 0.80 | 0.42 | +2.7 | **followed** |
| final | take Prospector | bias -0.3 | 0.18 | 0.46 | +2.6 | **followed** |
| final | take Craftsman | bias -0.3 | 0.20 | 0.36 | +1.6 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.04 | 0.00 | +1.4 | **dropped** |
| final | take Captain | bias +0.6 | 0.56 | 0.62 | -0.5 | **ignored** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v21 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Prospector | bias -0.2 | 0.17 | 0.60 | +2.7 | **followed** |
| opening | build Small Indigo Plant | bias +0.3 | 0.96 | 0.84 | +1.4 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.62 | 0.56 | -0.4 | **ignored** |
| opening | take Trader | bias -0.2 | 0.42 | 0.36 | -0.4 | **dropped** |
| middle | take Trader | bias +0.2 | 1.71 | 0.84 | +3.3 | **followed** |
| middle | build Large Market | bias -0.8 | 0.21 | 0.24 | +0.3 | **dropped** |
| middle | build Large Indigo Plant | bias +0.3 | 0.00 | 0.00 | +0.0 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.17 | 0.04 | -1.4 | **dropped** |
| final | take Prospector | bias -0.3 | 0.12 | 0.56 | +3.0 | **followed** |
| final | take Builder | bias +0.3 | 1.00 | 0.48 | +2.3 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.16 | +2.1 | **followed** |
| final | take Craftsman | bias -0.3 | 0.12 | 0.40 | +2.0 | **followed** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.00 | 0.00 | +0.0 | **dropped** |
| final | take Captain | bias +0.6 | 0.58 | 0.64 | -0.3 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v21 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Mayor | bias +0.2 | 0.85 | 0.48 | +2.1 | **followed** |
| opening | take Trader | bias -0.2 | 0.27 | 0.32 | +0.4 | **dropped** |
| opening | build Large Market | bias -0.3 | 0.00 | 0.00 | +0.0 | **dropped** |
| middle | take Trader | bias +0.2 | 1.73 | 0.84 | +3.1 | **followed** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.04 | +1.0 | **dropped** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +1.8 | **weak** |
| final | take Builder | bias +0.3 | 0.62 | 0.36 | +1.6 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.08 | 0.00 | +1.4 | **dropped** |
| final | take Prospector | bias -0.3 | 0.23 | 0.36 | +0.9 | **weak** |
| final | take Craftsman | bias -0.3 | 0.27 | 0.32 | +0.3 | **weak** |
| final | take Captain | bias +0.6 | 0.54 | 0.60 | -0.3 | **ignored** |

Summary (all groups): followed 12, weak 5, ignored 4, rare 0, indirect 0, dropped 14

# Rule check: v23 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v23 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Factory | bias +1 | 0.12 | 0.00 | +2.6 | **followed** |
| middle | build Large Sugar Mill | bias -2.5 | 0.28 | 0.44 | +1.7 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.74 | 1.00 | +1.6 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.10 | 0.14 | +0.6 | **weak** |
| middle | build Fortress | bias +0.8 | 0.06 | 0.12 | -1.0 | **ignored** |
| final | build Coffee Roaster | bias -1 | 0.02 | 0.24 | +3.4 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.16 | 0.40 | +2.7 | **followed** |
| final | build Large Market | bias -0.8 | 0.02 | 0.10 | +1.7 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.04 | 0.10 | +1.2 | **weak** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v23 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Factory | bias +1 | 0.20 | 0.00 | +2.4 | **followed** |
| middle | plant Sugar | bias -0.5 | 0.72 | 1.28 | +2.2 | **followed** |
| middle | build Small Sugar Mill | bias -1 | 0.04 | 0.24 | +2.1 | **followed** |
| middle | build Large Sugar Mill | bias -2.5 | 0.36 | 0.48 | +0.8 | **weak** |
| middle | build Fortress | bias +0.8 | 0.08 | 0.24 | -1.5 | **ignored** |
| final | build a production building | production weight 1 -> 0.5 | 0.04 | 0.48 | +4.0 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.00 | 0.32 | +3.4 | **followed** |
| final | build Tobacco Storage | bias -0.7 | 0.00 | 0.12 | +1.8 | **weak** |
| final | build Large Market | bias -0.8 | 0.00 | 0.04 | +1.0 | **weak** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v23 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Large Sugar Mill | bias -2.5 | 0.20 | 0.40 | +1.5 | **weak** |
| middle | build Factory | bias +1 | 0.04 | 0.00 | +1.0 | **weak** |
| middle | build Fortress | bias +0.8 | 0.04 | 0.00 | +1.0 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.76 | 0.72 | -0.2 | **ignored** |
| middle | build Small Sugar Mill | bias -1 | 0.16 | 0.04 | -1.4 | **ignored** |
| final | build Coffee Roaster | bias -1 | 0.04 | 0.16 | +1.4 | **weak** |
| final | build Large Market | bias -0.8 | 0.04 | 0.16 | +1.4 | **weak** |
| final | build a production building | production weight 1 -> 0.5 | 0.28 | 0.32 | +0.3 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.08 | 0.08 | -0.0 | **ignored** |

Summary (all groups): followed 8, weak 14, ignored 5, rare 0, indirect 0, dropped 0

# Rule check: v24 against v16, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v24 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.30 | 0.34 | +0.4 | **dropped** |
| middle | take Trader | bias +0.2 | 1.46 | 0.84 | +3.1 | **followed** |
| middle | build Factory | bias +1 | 0.12 | 0.00 | +2.6 | **followed** |
| middle | build Large Sugar Mill | bias -2.5 | 0.24 | 0.44 | +2.1 | **followed** |
| middle | plant Sugar | bias -0.5 | 0.70 | 1.00 | +1.8 | **weak** |
| middle | build Small Sugar Mill | bias -1 | 0.06 | 0.14 | +1.3 | **weak** |
| middle | build Wharf | bias -0.6 | 0.02 | 0.04 | +0.6 | **dropped** |
| middle | build Fortress | bias +0.8 | 0.08 | 0.12 | -0.7 | **ignored** |
| final | take Prospector | bias -0.3 | 0.14 | 0.46 | +3.2 | **followed** |
| final | build Coffee Roaster | bias -1 | 0.04 | 0.24 | +3.0 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.14 | +2.8 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.18 | 0.40 | +2.5 | **followed** |
| final | take Captain | bias +0.6 | 0.86 | 0.62 | +1.8 | **weak** |
| final | build Large Market | bias -0.8 | 0.02 | 0.10 | +1.7 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.04 | 0.00 | +1.4 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.28 | 0.36 | +0.8 | **weak** |
| final | take Builder | bias +0.3 | 0.50 | 0.42 | +0.7 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.08 | 0.10 | +0.3 | **weak** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v24 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Indigo Plant | bias +0.3 | 0.96 | 0.84 | +1.4 | **dropped** |
| opening | take Prospector | bias -0.2 | 0.38 | 0.60 | +1.2 | **weak** |
| opening | take Trader | bias -0.2 | 0.27 | 0.36 | +0.7 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.54 | 0.56 | +0.1 | **weak** |
| middle | plant Sugar | bias -0.5 | 0.58 | 1.28 | +2.9 | **followed** |
| middle | take Trader | bias +0.2 | 1.46 | 0.84 | +2.3 | **followed** |
| middle | build Factory | bias +1 | 0.15 | 0.00 | +2.1 | **followed** |
| middle | build Small Sugar Mill | bias -1 | 0.04 | 0.24 | +2.1 | **followed** |
| middle | build Large Sugar Mill | bias -2.5 | 0.27 | 0.48 | +1.6 | **weak** |
| middle | build Large Indigo Plant | bias +0.3 | 0.04 | 0.00 | +1.0 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.04 | +1.0 | **dropped** |
| middle | build Fortress | bias +0.8 | 0.15 | 0.24 | -0.8 | **ignored** |
| final | build Coffee Roaster | bias -1 | 0.04 | 0.32 | +2.7 | **followed** |
| final | take Prospector | bias -0.3 | 0.15 | 0.56 | +2.7 | **followed** |
| final | build a production building | production weight 1 -> 0.5 | 0.15 | 0.48 | +2.6 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.16 | +2.1 | **followed** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.04 | 0.00 | +1.0 | **dropped** |
| final | build Large Market | bias -0.8 | 0.00 | 0.04 | +1.0 | **weak** |
| final | take Captain | bias +0.6 | 0.81 | 0.64 | +0.9 | **weak** |
| final | take Craftsman | bias -0.3 | 0.31 | 0.40 | +0.6 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.08 | 0.12 | +0.5 | **weak** |
| final | take Builder | bias +0.3 | 0.54 | 0.48 | +0.3 | **weak** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v24 | v16 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Mayor | bias +0.2 | 0.54 | 0.48 | +0.4 | **weak** |
| opening | take Trader | bias -0.2 | 0.33 | 0.32 | -0.1 | **dropped** |
| middle | take Trader | bias +0.2 | 1.46 | 0.84 | +2.0 | **followed** |
| middle | build Large Sugar Mill | bias -2.5 | 0.21 | 0.40 | +1.5 | **weak** |
| middle | build Factory | bias +1 | 0.08 | 0.00 | +1.4 | **weak** |
| middle | build Fortress | bias +0.8 | 0.00 | 0.00 | +0.0 | **rare** |
| middle | build Wharf | bias -0.6 | 0.04 | 0.04 | -0.0 | **dropped** |
| middle | plant Sugar | bias -0.5 | 0.83 | 0.72 | -0.6 | **ignored** |
| middle | build Small Sugar Mill | bias -1 | 0.08 | 0.04 | -0.6 | **ignored** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +1.8 | **weak** |
| final | take Prospector | bias -0.3 | 0.12 | 0.36 | +1.8 | **weak** |
| final | take Captain | bias +0.6 | 0.92 | 0.60 | +1.6 | **weak** |
| final | build Coffee Roaster | bias -1 | 0.04 | 0.16 | +1.4 | **weak** |
| final | build Large Market | bias -0.8 | 0.04 | 0.16 | +1.4 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.04 | 0.00 | +1.0 | **dropped** |
| final | build a production building | production weight 1 -> 0.5 | 0.21 | 0.32 | +0.9 | **weak** |
| final | take Builder | bias +0.3 | 0.46 | 0.36 | +0.6 | **weak** |
| final | take Craftsman | bias -0.3 | 0.25 | 0.32 | +0.5 | **weak** |
| final | build Tobacco Storage | bias -0.7 | 0.08 | 0.08 | -0.0 | **ignored** |

Summary (all groups): followed 16, weak 26, ignored 5, rare 1, indirect 0, dropped 11


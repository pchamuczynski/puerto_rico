# League: 50 games, reference v15

| version | seats | win % | avg VP | games with v15 | win % - v15 | z | VP - v15 |
|---|---|---|---|---|---|---|---|
| v20 | 50 | 28.0 +-6.3 | 34.30 | 50 | +8.0 +-9.6 | +0.8 | +0.24 +-0.87 |
| v16 | 50 | 27.0 +-5.8 | 34.84 | 50 | +7.0 +-9.1 | +0.8 | +0.78 +-0.94 |
| v19 | 50 | 25.0 +-5.8 | 34.30 | 50 | +5.0 +-9.1 | +0.6 | +0.24 +-0.99 |
| v15 | 50 | 20.0 +-5.5 | 34.06 | | | | |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v15 | win % - v15 | z | VP - v15 |
|---|---|---|---|---|---|---|---|
| v19 | 25 | 34.0 +-9.0 | 35.44 | | | | |
| v16 | 26 | 21.2 +-7.4 | 33.69 | 13 | -7.7 +-16.8 | -0.5 | -1.00 +-2.08 |
| v20 | 24 | 20.8 +-7.9 | 33.58 | 12 | +12.5 +-16.4 | +0.8 | -0.50 +-1.72 |
| v15 | 25 | 18.0 +-7.6 | 32.44 | | | | |

## Seats that start with corn

| version | seats | win % | avg VP | games with v15 | win % - v15 | z | VP - v15 |
|---|---|---|---|---|---|---|---|
| v20 | 26 | 34.6 +-9.5 | 34.96 | 13 | +26.9 +-18.4 | +1.5 | +1.08 +-1.87 |
| v16 | 24 | 33.3 +-8.9 | 36.08 | 12 | -29.2 +-15.6 | -1.9 | -1.67 +-1.55 |
| v15 | 25 | 22.0 +-8.2 | 35.68 | | | | |
| v19 | 25 | 16.0 +-6.9 | 33.16 | | | | |
# Rule check: v16 against v15, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v16 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Market | bias +0.3 | 0.14 | 0.00 | +2.8 | **followed** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v16 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 1.00 | +99.0 | **followed** |
| opening | build Small Market | bias +0.8 | 0.96 | 0.00 | +25.0 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.50 | 2.44 | +5.8 | **followed** |
| opening | take Prospector | bias -0.2 | 0.38 | 1.40 | +5.1 | **followed** |
| opening | plant Indigo | bias -0.3 | 0.04 | 0.44 | +3.3 | **followed** |
| opening | build Large Market | bias +0.3 | 0.27 | 0.00 | +3.0 | **followed** |
| opening | plant Quarry | bias +0.4 | 0.15 | 0.20 | -0.4 | **ignored** |
| opening | build Small Indigo Plant | bias -0.3 | 0.92 | 0.64 | -2.5 | **ignored** |
| middle | build Large Indigo Plant | bias -0.3 | 0.00 | 0.00 | +0.0 | **rare** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v16 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Mayor | bias +0.2 | 1.00 | 0.52 | +2.1 | **followed** |
| opening | build Tobacco Storage | bias +0.3 | 0.21 | 0.04 | +1.8 | **weak** |
| opening | build Small Market | bias +0.2 | 0.58 | 0.44 | +1.0 | **weak** |
| opening | build Large Market | bias +0.3 | 0.00 | 0.00 | +0.0 | **rare** |

Summary (all groups): followed 8, weak 2, ignored 2, rare 2, indirect 0, dropped 0

# Rule check: v19 against v15, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v19 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias +0.2 | 0.66 | 0.36 | +2.5 | **followed** |
| middle | build Wharf | bias +0.9 | 0.04 | 0.04 | +0.0 | **ignored** |
| middle | take Trader | bias +0.2 | 1.16 | 1.24 | -0.4 | **ignored** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.14 | +2.8 | **followed** |
| final | take Builder | bias +0.3 | 0.60 | 0.30 | +2.6 | **followed** |
| final | take Prospector | bias -0.3 | 0.24 | 0.46 | +1.9 | **weak** |
| final | take Captain | bias +0.3 | 0.78 | 0.66 | +0.9 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.08 | 0.04 | +0.8 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.30 | 0.38 | +0.7 | **weak** |

Summary (all groups): followed 3, weak 3, ignored 2, rare 0, indirect 0, dropped 1

# Rule check: v20 against v15, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v20 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.28 | 0.36 | +0.8 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.02 | 0.04 | +0.6 | **dropped** |
| middle | take Trader | bias +0.2 | 1.26 | 1.24 | +0.1 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.14 | +2.8 | **followed** |
| final | take Prospector | bias -0.3 | 0.18 | 0.46 | +2.6 | **followed** |
| final | take Builder | bias +0.3 | 0.52 | 0.30 | +2.1 | **followed** |
| final | take Craftsman | bias -0.3 | 0.32 | 0.38 | +0.5 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.04 | 0.04 | +0.0 | **dropped** |
| final | take Captain | bias +0.3 | 0.60 | 0.66 | -0.4 | **ignored** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v20 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 1.00 | +99.0 | **followed** |
| opening | build Small Market | bias +0.8 | 0.96 | 0.00 | +23.0 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.58 | 2.44 | +5.9 | **followed** |
| opening | take Prospector | bias -0.2 | 0.54 | 1.40 | +4.2 | **followed** |
| opening | plant Indigo | bias -0.3 | 0.00 | 0.44 | +3.8 | **followed** |
| opening | build Large Market | bias +0.3 | 0.29 | 0.00 | +3.1 | **followed** |
| opening | take Trader | bias -0.2 | 0.25 | 0.44 | +1.2 | **dropped** |
| opening | plant Quarry | bias +0.4 | 0.33 | 0.20 | +0.8 | **weak** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.04 | +1.0 | **dropped** |
| middle | take Trader | bias +0.2 | 1.25 | 1.24 | +0.0 | **weak** |
| middle | build Large Market | bias -0.8 | 0.12 | 0.08 | -0.5 | **dropped** |
| final | take Prospector | bias -0.3 | 0.08 | 0.44 | +2.5 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.16 | +2.1 | **followed** |
| final | take Builder | bias +0.3 | 0.58 | 0.32 | +1.6 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.08 | 0.00 | +1.4 | **dropped** |
| final | take Captain | bias +0.3 | 0.58 | 0.60 | -0.1 | **ignored** |
| final | take Craftsman | bias -0.3 | 0.33 | 0.32 | -0.1 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v20 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Mayor | bias +0.2 | 0.81 | 0.52 | +1.5 | **weak** |
| opening | build Tobacco Storage | bias +0.3 | 0.15 | 0.04 | +1.4 | **weak** |
| opening | build Small Market | bias +0.2 | 0.58 | 0.44 | +1.0 | **weak** |
| opening | take Trader | bias -0.2 | 0.31 | 0.28 | -0.2 | **dropped** |
| middle | take Trader | bias +0.2 | 1.27 | 1.24 | +0.1 | **weak** |
| middle | build Wharf | bias -0.6 | 0.04 | 0.04 | +0.0 | **dropped** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +1.8 | **weak** |
| final | take Builder | bias +0.3 | 0.46 | 0.28 | +1.3 | **weak** |
| final | take Prospector | bias -0.3 | 0.27 | 0.48 | +1.3 | **weak** |
| final | take Craftsman | bias -0.3 | 0.31 | 0.44 | +0.8 | **weak** |
| final | take Captain | bias +0.3 | 0.62 | 0.72 | -0.5 | **ignored** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.00 | 0.08 | -1.4 | **dropped** |

Summary (all groups): followed 11, weak 13, ignored 4, rare 0, indirect 0, dropped 10


# League: 50 games, reference v15

| version | seats | win % | avg VP | games with v15 | win % - v15 | z | VP - v15 |
|---|---|---|---|---|---|---|---|
| v16 | 50 | 40.3 +-6.7 | 35.46 | 50 | +29.0 +-8.8 | +3.3 | +1.62 +-0.99 |
| v22 | 50 | 27.3 +-5.9 | 33.72 | 50 | +16.0 +-7.8 | +2.1 | -0.12 +-0.79 |
| v21 | 50 | 21.0 +-5.5 | 34.22 | 50 | +9.7 +-7.4 | +1.3 | +0.38 +-0.89 |
| v15 | 50 | 11.3 +-4.1 | 33.84 | | | | |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v15 | win % - v15 | z | VP - v15 |
|---|---|---|---|---|---|---|---|
| v16 | 26 | 43.6 +-9.3 | 35.15 | 13 | +42.3 +-13.7 | +3.1 | +1.92 +-1.76 |
| v22 | 24 | 22.2 +-7.9 | 33.54 | 12 | +0.0 +-18.5 | +0.0 | +0.17 +-1.65 |
| v21 | 25 | 16.0 +-7.5 | 32.60 | | | | |
| v15 | 25 | 11.3 +-5.8 | 34.96 | | | | |

## Seats that start with corn

| version | seats | win % | avg VP | games with v15 | win % - v15 | z | VP - v15 |
|---|---|---|---|---|---|---|---|
| v16 | 24 | 36.8 +-9.6 | 35.79 | 12 | +20.8 +-22.6 | +0.9 | -1.67 +-2.14 |
| v22 | 26 | 32.1 +-8.7 | 33.88 | 13 | +34.6 +-13.1 | +2.6 | +0.92 +-1.24 |
| v21 | 25 | 26.0 +-8.2 | 35.84 | | | | |
| v15 | 25 | 11.3 +-5.8 | 32.72 | | | | |
# Rule check: v16 against v15, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v16 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Market | bias +0.3 | 0.10 | 0.00 | +2.3 | **followed** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v16 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.04 | 1.00 | +25.0 | **followed** |
| opening | build Small Market | bias +0.8 | 0.96 | 0.04 | +16.6 | **followed** |
| opening | plant Indigo | bias -0.3 | 0.00 | 0.76 | +6.4 | **followed** |
| opening | take Prospector | bias -0.2 | 0.42 | 1.52 | +5.7 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.38 | 2.32 | +5.1 | **followed** |
| opening | plant Quarry | bias +0.4 | 0.50 | 0.08 | +3.3 | **followed** |
| opening | build Large Market | bias +0.3 | 0.19 | 0.00 | +2.4 | **followed** |
| opening | build Small Indigo Plant | bias -0.3 | 0.88 | 0.76 | -1.2 | **ignored** |
| middle | build Large Indigo Plant | bias -0.3 | 0.08 | 0.00 | -1.4 | **ignored** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v16 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Market | bias +0.2 | 0.50 | 0.00 | +4.8 | **followed** |
| opening | take Mayor | bias +0.2 | 0.92 | 0.36 | +3.4 | **followed** |
| opening | build Tobacco Storage | bias +0.3 | 0.17 | 0.00 | +2.1 | **followed** |
| opening | build Large Market | bias +0.3 | 0.00 | 0.00 | +0.0 | **rare** |

Summary (all groups): followed 11, weak 0, ignored 2, rare 1, indirect 0, dropped 0

# Rule check: v21 against v15, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v21 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.58 | 0.20 | -3.8 | **dropped** |
| middle | take Trader | bias +0.2 | 1.30 | 1.18 | +0.6 | **weak** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.00 | +0.0 | **dropped** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.20 | +3.5 | **followed** |
| final | take Craftsman | bias -0.3 | 0.22 | 0.54 | +2.9 | **followed** |
| final | take Builder | bias +0.3 | 0.56 | 0.34 | +1.9 | **weak** |
| final | take Captain | bias +0.6 | 0.74 | 0.58 | +1.1 | **weak** |
| final | take Prospector | bias -0.3 | 0.26 | 0.30 | +0.4 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.04 | 0.04 | +0.0 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v21 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 1.00 | +99.0 | **followed** |
| opening | build Small Market | bias +0.8 | 1.00 | 0.04 | +24.0 | **followed** |
| opening | take Prospector | bias -0.4 | 0.24 | 1.52 | +6.9 | **followed** |
| opening | plant Indigo | bias -0.3 | 0.00 | 0.76 | +6.4 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.44 | 2.32 | +5.5 | **followed** |
| opening | build Large Market | bias +0.3 | 0.32 | 0.00 | +3.4 | **followed** |
| opening | take Trader | bias -0.2 | 0.72 | 0.20 | -3.5 | **dropped** |
| middle | build Large Market | bias -0.8 | 0.00 | 0.08 | +1.4 | **dropped** |
| middle | take Trader | bias +0.2 | 1.28 | 1.24 | +0.1 | **weak** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.00 | +0.0 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.24 | 0.60 | +2.2 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.16 | +2.1 | **followed** |
| final | take Builder | bias +0.3 | 0.56 | 0.36 | +1.2 | **weak** |
| final | take Captain | bias +0.6 | 0.64 | 0.52 | +0.6 | **weak** |
| final | take Prospector | bias -0.3 | 0.20 | 0.20 | -0.0 | **ignored** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.00 | 0.08 | -1.4 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v21 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Market | bias +0.2 | 0.44 | 0.00 | +4.3 | **followed** |
| opening | build Tobacco Storage | bias +0.3 | 0.32 | 0.00 | +3.4 | **followed** |
| opening | take Mayor | bias +0.4 | 1.04 | 0.36 | +3.2 | **followed** |
| opening | take Trader | bias -0.2 | 0.44 | 0.20 | -1.8 | **dropped** |
| middle | take Trader | bias +0.2 | 1.32 | 1.12 | +0.7 | **weak** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.00 | +0.0 | **dropped** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.24 | +2.8 | **followed** |
| final | take Craftsman | bias -0.3 | 0.20 | 0.48 | +2.0 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.08 | 0.00 | +1.4 | **dropped** |
| final | take Builder | bias +0.3 | 0.56 | 0.32 | +1.4 | **weak** |
| final | take Captain | bias +0.6 | 0.84 | 0.64 | +1.0 | **weak** |
| final | take Prospector | bias -0.3 | 0.32 | 0.40 | +0.5 | **weak** |

Summary (all groups): followed 14, weak 12, ignored 1, rare 0, indirect 0, dropped 10

# Rule check: v22 against v15, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v22 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.42 | 0.20 | -2.2 | **dropped** |
| middle | take Trader | bias +0.2 | 1.72 | 1.18 | +2.7 | **followed** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.00 | +0.0 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.14 | 0.54 | +3.9 | **followed** |
| final | take Builder | bias +0.3 | 0.72 | 0.34 | +3.3 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.02 | 0.20 | +3.0 | **followed** |
| final | take Prospector | bias -0.3 | 0.10 | 0.30 | +2.4 | **followed** |
| final | take Captain | bias +0.6 | 0.86 | 0.58 | +2.0 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.00 | 0.04 | -1.4 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v22 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 1.00 | +99.0 | **followed** |
| opening | build Small Market | bias +0.8 | 0.96 | 0.04 | +15.9 | **followed** |
| opening | plant Indigo | bias -0.3 | 0.00 | 0.76 | +6.4 | **followed** |
| opening | take Prospector | bias -0.4 | 0.33 | 1.52 | +6.2 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.58 | 2.32 | +4.9 | **followed** |
| opening | build Large Market | bias +0.3 | 0.25 | 0.00 | +2.8 | **followed** |
| opening | take Trader | bias -0.2 | 0.62 | 0.20 | -2.7 | **dropped** |
| middle | take Trader | bias +0.2 | 1.79 | 1.24 | +2.0 | **weak** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.00 | +0.0 | **dropped** |
| middle | build Large Market | bias -0.8 | 0.08 | 0.08 | -0.0 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.17 | 0.60 | +2.7 | **followed** |
| final | take Builder | bias +0.3 | 0.71 | 0.36 | +2.0 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.04 | 0.16 | +1.4 | **weak** |
| final | take Captain | bias +0.6 | 0.79 | 0.52 | +1.2 | **weak** |
| final | take Prospector | bias -0.3 | 0.17 | 0.20 | +0.3 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.00 | 0.08 | -1.4 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v22 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Mayor | bias +0.4 | 0.85 | 0.36 | +2.3 | **followed** |
| opening | build Tobacco Storage | bias +0.3 | 0.15 | 0.00 | +2.1 | **followed** |
| opening | build Small Market | bias +0.2 | 0.12 | 0.00 | +1.8 | **weak** |
| opening | take Trader | bias -0.2 | 0.23 | 0.20 | -0.3 | **dropped** |
| middle | take Trader | bias +0.2 | 1.65 | 1.12 | +1.8 | **weak** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.00 | +0.0 | **dropped** |
| final | take Prospector | bias -0.3 | 0.04 | 0.40 | +3.0 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.24 | +2.8 | **followed** |
| final | take Craftsman | bias -0.3 | 0.12 | 0.48 | +2.7 | **followed** |
| final | take Builder | bias +0.3 | 0.73 | 0.32 | +2.5 | **followed** |
| final | take Captain | bias +0.6 | 0.92 | 0.64 | +1.6 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.00 | 0.00 | +0.0 | **dropped** |

Summary (all groups): followed 19, weak 8, ignored 0, rare 0, indirect 0, dropped 10


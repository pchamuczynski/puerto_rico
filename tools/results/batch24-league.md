# League: 50 games, reference v15

| version | seats | win % | avg VP | games with v15 | win % - v15 | z | VP - v15 |
|---|---|---|---|---|---|---|---|
| v21 | 50 | 41.7 +-6.8 | 37.00 | 50 | +25.7 +-9.5 | +2.7 | +3.42 +-1.00 |
| v16 | 50 | 24.7 +-5.9 | 35.20 | 50 | +8.7 +-8.6 | +1.0 | +1.62 +-1.00 |
| v20 | 50 | 17.7 +-5.1 | 34.50 | 50 | +1.7 +-7.7 | +0.2 | +0.92 +-0.93 |
| v15 | 50 | 16.0 +-4.8 | 33.58 | | | | |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v15 | win % - v15 | z | VP - v15 |
|---|---|---|---|---|---|---|---|
| v21 | 26 | 55.1 +-9.4 | 38.00 | 13 | +25.6 +-16.5 | +1.6 | +3.85 +-2.64 |
| v16 | 24 | 29.2 +-9.0 | 34.75 | 12 | +4.2 +-17.9 | +0.2 | +0.33 +-1.96 |
| v15 | 25 | 12.0 +-6.6 | 32.96 | | | | |
| v20 | 25 | 12.0 +-6.0 | 34.00 | | | | |

## Seats that start with corn

| version | seats | win % | avg VP | games with v15 | win % - v15 | z | VP - v15 |
|---|---|---|---|---|---|---|---|
| v21 | 24 | 27.1 +-9.0 | 35.92 | 12 | +4.2 +-15.6 | +0.3 | +1.25 +-1.32 |
| v20 | 25 | 23.3 +-8.2 | 35.00 | | | | |
| v16 | 26 | 20.5 +-7.9 | 35.62 | 13 | -23.1 +-10.8 | -2.1 | +0.38 +-1.81 |
| v15 | 25 | 20.0 +-7.1 | 34.20 | | | | |
# Rule check: v16 against v15, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v16 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Market | bias +0.3 | 0.16 | 0.00 | +3.1 | **followed** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v16 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Market | bias +0.8 | 1.00 | 0.00 | +99.0 | **followed** |
| opening | build Large Indigo Plant | bias -2.4 | 0.04 | 1.00 | +23.0 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.46 | 2.64 | +8.3 | **followed** |
| opening | take Prospector | bias -0.2 | 0.50 | 1.60 | +5.0 | **followed** |
| opening | build Large Market | bias +0.3 | 0.33 | 0.00 | +3.4 | **followed** |
| opening | plant Indigo | bias -0.3 | 0.04 | 0.48 | +2.9 | **followed** |
| opening | plant Quarry | bias +0.4 | 0.29 | 0.24 | +0.4 | **weak** |
| opening | build Small Indigo Plant | bias -0.3 | 0.92 | 0.76 | -1.5 | **ignored** |
| middle | build Large Indigo Plant | bias -0.3 | 0.00 | 0.00 | +0.0 | **rare** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v16 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Market | bias +0.2 | 0.42 | 0.00 | +4.3 | **followed** |
| opening | build Large Market | bias +0.3 | 0.00 | 0.00 | +0.0 | **rare** |
| opening | build Tobacco Storage | bias +0.3 | 0.04 | 0.08 | -0.6 | **ignored** |
| opening | take Mayor | bias +0.2 | 0.38 | 0.56 | -1.2 | **ignored** |

Summary (all groups): followed 8, weak 1, ignored 3, rare 2, indirect 0, dropped 0

# Rule check: v20 against v15, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v20 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.46 | 0.38 | -0.7 | **dropped** |
| middle | take Trader | bias +0.2 | 1.48 | 1.08 | +2.2 | **followed** |
| middle | build Wharf | bias -0.6 | 0.02 | 0.00 | -1.0 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.20 | 0.54 | +3.1 | **followed** |
| final | take Builder | bias +0.3 | 0.64 | 0.36 | +2.1 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.08 | +2.1 | **followed** |
| final | take Prospector | bias -0.3 | 0.22 | 0.42 | +2.0 | **weak** |
| final | take Captain | bias +0.3 | 0.64 | 0.52 | +0.9 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.02 | 0.02 | +0.0 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v20 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Large Indigo Plant | bias -2.4 | 0.00 | 1.00 | +99.0 | **followed** |
| opening | build Small Market | bias +0.8 | 1.00 | 0.00 | +99.0 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.28 | 2.64 | +8.7 | **followed** |
| opening | take Prospector | bias -0.2 | 0.56 | 1.60 | +5.4 | **followed** |
| opening | build Large Market | bias +0.3 | 0.44 | 0.00 | +4.3 | **followed** |
| opening | plant Indigo | bias -0.3 | 0.00 | 0.48 | +3.4 | **followed** |
| opening | plant Quarry | bias +0.4 | 0.44 | 0.24 | +1.4 | **weak** |
| opening | take Trader | bias -0.2 | 0.48 | 0.40 | -0.5 | **dropped** |
| middle | take Trader | bias +0.2 | 1.40 | 0.96 | +1.8 | **weak** |
| middle | build Large Market | bias -0.8 | 0.04 | 0.20 | +1.8 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.00 | +0.0 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.24 | 0.60 | +2.3 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +1.8 | **weak** |
| final | take Builder | bias +0.3 | 0.60 | 0.32 | +1.5 | **weak** |
| final | take Prospector | bias -0.3 | 0.24 | 0.40 | +1.0 | **weak** |
| final | take Captain | bias +0.3 | 0.76 | 0.60 | +0.8 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.04 | 0.04 | +0.0 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v20 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Market | bias +0.2 | 0.48 | 0.00 | +4.7 | **followed** |
| opening | build Tobacco Storage | bias +0.3 | 0.36 | 0.08 | +2.5 | **followed** |
| opening | take Mayor | bias +0.2 | 0.92 | 0.56 | +2.0 | **weak** |
| opening | take Trader | bias -0.2 | 0.44 | 0.36 | -0.5 | **dropped** |
| middle | take Trader | bias +0.2 | 1.56 | 1.20 | +1.3 | **weak** |
| middle | build Wharf | bias -0.6 | 0.04 | 0.00 | -1.0 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.16 | 0.48 | +2.0 | **weak** |
| final | take Prospector | bias -0.3 | 0.20 | 0.44 | +1.8 | **weak** |
| final | take Builder | bias +0.3 | 0.68 | 0.40 | +1.5 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.04 | +1.0 | **weak** |
| final | take Captain | bias +0.3 | 0.52 | 0.44 | +0.5 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.00 | 0.00 | +0.0 | **dropped** |

Summary (all groups): followed 13, weak 15, ignored 0, rare 0, indirect 0, dropped 10

# Rule check: v21 against v15, 50 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v21 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Trader | bias -0.2 | 0.30 | 0.38 | +0.7 | **dropped** |
| middle | take Trader | bias +0.2 | 1.42 | 1.08 | +1.8 | **weak** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.00 | +0.0 | **dropped** |
| final | take Builder | bias +0.3 | 0.74 | 0.36 | +3.0 | **followed** |
| final | take Craftsman | bias -0.3 | 0.24 | 0.54 | +2.6 | **followed** |
| final | take Prospector | bias -0.3 | 0.18 | 0.42 | +2.4 | **followed** |
| final | take Captain | bias +0.6 | 0.80 | 0.52 | +2.1 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.08 | +2.1 | **followed** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.04 | 0.02 | +0.6 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v21 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Market | bias +0.8 | 1.00 | 0.00 | +99.0 | **followed** |
| opening | build Large Indigo Plant | bias -2.4 | 0.04 | 1.00 | +25.0 | **followed** |
| opening | take Prospector | bias -0.4 | 0.15 | 1.60 | +8.6 | **followed** |
| opening | build a production building | production weight 1 -> 0.5 | 1.46 | 2.64 | +7.4 | **followed** |
| opening | plant Indigo | bias -0.3 | 0.04 | 0.48 | +3.0 | **followed** |
| opening | build Large Market | bias +0.3 | 0.23 | 0.00 | +2.7 | **followed** |
| opening | take Trader | bias -0.2 | 0.27 | 0.40 | +0.8 | **dropped** |
| middle | take Trader | bias +0.2 | 1.27 | 0.96 | +1.3 | **weak** |
| middle | build Large Market | bias -0.8 | 0.15 | 0.20 | +0.4 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.00 | +0.0 | **dropped** |
| final | take Craftsman | bias -0.3 | 0.23 | 0.60 | +2.4 | **followed** |
| final | take Builder | bias +0.3 | 0.69 | 0.32 | +2.1 | **followed** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.12 | +1.8 | **weak** |
| final | take Prospector | bias -0.3 | 0.23 | 0.40 | +1.1 | **weak** |
| final | take Captain | bias +0.6 | 0.73 | 0.60 | +0.7 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.08 | 0.04 | +0.6 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v21 | v15 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Mayor | bias +0.4 | 0.79 | 0.56 | +1.6 | **weak** |
| opening | build Small Market | bias +0.2 | 0.08 | 0.00 | +1.4 | **weak** |
| opening | take Trader | bias -0.2 | 0.33 | 0.36 | +0.2 | **dropped** |
| opening | build Tobacco Storage | bias +0.3 | 0.00 | 0.08 | -1.4 | **ignored** |
| middle | take Trader | bias +0.2 | 1.58 | 1.20 | +1.3 | **weak** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.00 | +0.0 | **dropped** |
| final | take Prospector | bias -0.3 | 0.12 | 0.44 | +2.6 | **followed** |
| final | take Captain | bias +0.6 | 0.88 | 0.44 | +2.3 | **followed** |
| final | take Builder | bias +0.3 | 0.79 | 0.40 | +2.1 | **followed** |
| final | take Craftsman | bias -0.3 | 0.25 | 0.48 | +1.4 | **weak** |
| final | build Construction Hut | bias -1.4 | 0.00 | 0.04 | +1.0 | **weak** |
| final | take a quarry | quarry weight 0.6 -> 1 | 0.00 | 0.00 | +0.0 | **dropped** |

Summary (all groups): followed 16, weak 10, ignored 1, rare 0, indirect 0, dropped 10


# League: 80 games, reference v29

| version | seats | win % | avg VP | games with v29 | win % - v29 | z | VP - v29 |
|---|---|---|---|---|---|---|---|
| v29 | 80 | 34.8 +-5.1 | 34.66 | | | | |
| v34 | 80 | 23.5 +-4.4 | 33.35 | 80 | -11.2 +-8.1 | -1.4 | -1.31 +-0.85 |
| v35 | 80 | 22.5 +-4.5 | 33.36 | 80 | -12.3 +-8.1 | -1.5 | -1.30 +-0.78 |
| v36 | 80 | 19.2 +-4.1 | 33.51 | 80 | -15.6 +-7.6 | -2.0 | -1.15 +-0.75 |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v29 | win % - v29 | z | VP - v29 |
|---|---|---|---|---|---|---|---|
| v29 | 40 | 30.0 +-7.1 | 33.33 | | | | |
| v35 | 40 | 27.5 +-6.9 | 33.45 | | | | |
| v34 | 40 | 24.6 +-6.4 | 33.35 | 20 | +5.0 +-16.6 | +0.3 | +0.70 +-1.42 |
| v36 | 40 | 16.2 +-5.5 | 32.85 | 20 | -25.0 +-12.8 | -1.9 | -0.50 +-1.32 |

## Seats that start with corn

| version | seats | win % | avg VP | games with v29 | win % - v29 | z | VP - v29 |
|---|---|---|---|---|---|---|---|
| v29 | 40 | 39.6 +-7.4 | 36.00 | | | | |
| v34 | 40 | 22.5 +-6.2 | 33.35 | 20 | -32.5 +-15.1 | -2.2 | -2.50 +-1.33 |
| v36 | 40 | 22.1 +-6.2 | 34.17 | 20 | -22.5 +-13.8 | -1.6 | -2.05 +-1.50 |
| v35 | 40 | 17.5 +-5.8 | 33.27 | | | | |
# Rule check: v34 against v29, 80 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v34 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias +0.3 | 0.31 | 0.28 | +0.5 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.03 | 0.01 | -0.6 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v34 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Indigo Plant | bias +0.3 | 0.82 | 0.78 | +0.6 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.60 | 0.45 | -1.1 | **ignored** |
| middle | build Large Indigo Plant | bias +0.3 | 0.42 | 0.33 | +0.9 | **dropped** |
| middle | build Hospice | bias +0.3 | 0.30 | 0.25 | +0.5 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.05 | 0.00 | -1.4 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v34 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Wharf | bias -0.6 | 0.00 | 0.03 | +1.0 | **dropped** |
| middle | build Hospice | bias +0.3 | 0.33 | 0.30 | +0.2 | **dropped** |

Summary (all groups): followed 0, weak 0, ignored 1, rare 0, indirect 0, dropped 8

# Rule check: v35 against v29, 80 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v35 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias -0.7 | 0.12 | 0.28 | +2.4 | **followed** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.01 | +1.0 | **dropped** |
| final | build Hospice | bias -1 | 0.10 | 0.28 | +2.9 | **followed** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v35 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Indigo Plant | bias +0.3 | 0.82 | 0.78 | +0.6 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.42 | 0.45 | +0.2 | **weak** |
| middle | build Large Indigo Plant | bias +0.3 | 0.47 | 0.33 | +1.4 | **dropped** |
| middle | build Hospice | bias -0.7 | 0.17 | 0.25 | +0.8 | **weak** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.00 | +0.0 | **dropped** |
| final | build Hospice | bias -1 | 0.07 | 0.33 | +2.9 | **followed** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v35 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias -0.7 | 0.07 | 0.30 | +2.7 | **followed** |
| middle | build Wharf | bias -0.6 | 0.00 | 0.03 | +1.0 | **dropped** |
| final | build Hospice | bias -1 | 0.12 | 0.23 | +1.2 | **weak** |

Summary (all groups): followed 4, weak 3, ignored 0, rare 0, indirect 0, dropped 5

# Rule check: v36 against v29, 80 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v36 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias -0.7 | 0.09 | 0.28 | +3.2 | **followed** |
| middle | build Wharf | bias -0.6 | 0.03 | 0.01 | -0.6 | **dropped** |
| final | build Hospice | bias -1 | 0.14 | 0.28 | +2.2 | **followed** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v36 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Indigo Plant | bias +0.3 | 0.90 | 0.78 | +1.5 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.50 | 0.45 | -0.4 | **ignored** |
| middle | build Large Indigo Plant | bias +0.3 | 0.60 | 0.33 | +2.5 | **dropped** |
| middle | build Hospice | bias -0.7 | 0.10 | 0.25 | +1.8 | **weak** |
| middle | build Wharf | bias -0.6 | 0.03 | 0.00 | -1.0 | **dropped** |
| final | build Hospice | bias -1 | 0.07 | 0.33 | +2.9 | **followed** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v36 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| opening | take Settler | bias +1 | 0.80 | 0.45 | +2.4 | **followed** |
| opening | take Captain | bias -0.6 | 0.33 | 0.55 | +1.7 | **weak** |
| middle | build Hospice | bias -0.7 | 0.07 | 0.30 | +2.7 | **followed** |
| middle | build Wharf | bias -0.6 | 0.03 | 0.03 | -0.0 | **dropped** |
| final | build Hospice | bias -1 | 0.20 | 0.23 | +0.3 | **weak** |

Summary (all groups): followed 5, weak 3, ignored 1, rare 0, indirect 0, dropped 5


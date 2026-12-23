# League: 80 games, reference v29

| version | seats | win % | avg VP | games with v29 | win % - v29 | z | VP - v29 |
|---|---|---|---|---|---|---|---|
| v29 | 80 | 27.3 +-4.8 | 34.71 | | | | |
| v33 | 80 | 25.6 +-4.8 | 35.34 | 80 | -1.7 +-7.9 | -0.2 | +0.62 +-0.86 |
| v30 | 80 | 24.2 +-4.5 | 35.67 | 80 | -3.1 +-7.7 | -0.4 | +0.96 +-0.93 |
| v34 | 80 | 22.9 +-4.4 | 35.36 | 80 | -4.4 +-7.5 | -0.6 | +0.65 +-0.92 |

## Seats that start with indigo

| version | seats | win % | avg VP | games with v29 | win % - v29 | z | VP - v29 |
|---|---|---|---|---|---|---|---|
| v34 | 40 | 23.8 +-6.5 | 34.08 | 20 | +12.5 +-13.5 | +0.9 | +1.15 +-1.61 |
| v30 | 40 | 19.6 +-5.8 | 35.73 | 20 | -2.5 +-13.8 | -0.2 | +3.25 +-1.65 |
| v33 | 40 | 17.5 +-5.8 | 33.92 | | | | |
| v29 | 40 | 17.1 +-5.8 | 33.50 | | | | |

## Seats that start with corn

| version | seats | win % | avg VP | games with v29 | win % - v29 | z | VP - v29 |
|---|---|---|---|---|---|---|---|
| v29 | 40 | 37.5 +-7.3 | 35.92 | | | | |
| v33 | 40 | 33.8 +-7.5 | 36.75 | | | | |
| v30 | 40 | 28.7 +-6.9 | 35.62 | 20 | -15.0 +-16.7 | -0.9 | -0.65 +-1.81 |
| v34 | 40 | 22.1 +-6.2 | 36.65 | 20 | -12.5 +-17.0 | -0.7 | -1.00 +-1.88 |
# Rule check: v30 against v29, 80 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v30 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Wharf | bias -0.6 | 0.03 | 0.06 | +1.2 | **dropped** |
| middle | build Hospice | bias +0.3 | 0.34 | 0.28 | +0.9 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v30 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Indigo Plant | bias +0.3 | 0.85 | 0.70 | +1.6 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.53 | 0.33 | -1.6 | **ignored** |
| middle | build Hospice | bias +0.3 | 0.33 | 0.28 | +0.5 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.05 | 0.07 | +0.5 | **dropped** |
| middle | build Large Indigo Plant | bias +0.3 | 0.40 | 0.42 | -0.2 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v30 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Wharf | bias -0.6 | 0.00 | 0.05 | +1.4 | **dropped** |
| middle | build Hospice | bias +0.3 | 0.35 | 0.28 | +0.7 | **dropped** |

Summary (all groups): followed 0, weak 0, ignored 1, rare 0, indirect 0, dropped 8

# Rule check: v33 against v29, 80 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v33 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias -0.7 | 0.09 | 0.28 | +3.2 | **followed** |
| middle | build Wharf | bias -0.6 | 0.04 | 0.06 | +0.7 | **dropped** |
| final | build Hospice | bias -1 | 0.09 | 0.16 | +1.4 | **weak** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v33 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Indigo Plant | bias +0.3 | 0.90 | 0.70 | +2.3 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.45 | 0.33 | -1.0 | **ignored** |
| middle | build Hospice | bias -0.7 | 0.03 | 0.28 | +3.3 | **followed** |
| middle | build Wharf | bias -0.6 | 0.03 | 0.07 | +1.0 | **dropped** |
| middle | build Large Indigo Plant | bias +0.3 | 0.50 | 0.42 | +0.7 | **dropped** |
| final | build Hospice | bias -1 | 0.15 | 0.23 | +0.9 | **weak** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v33 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias -0.7 | 0.15 | 0.28 | +1.4 | **weak** |
| middle | build Wharf | bias -0.6 | 0.05 | 0.05 | -0.0 | **dropped** |
| final | build Hospice | bias -1 | 0.03 | 0.10 | +1.4 | **weak** |

Summary (all groups): followed 2, weak 4, ignored 1, rare 0, indirect 0, dropped 5

# Rule check: v34 against v29, 80 games

Count per player in the phase; z > 0 means the rule's direction.

## All seats

| phase | action | rule | v34 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias +0.3 | 0.25 | 0.25 | +0.0 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.05 | 0.05 | -0.0 | **dropped** |

## Seats that start with indigo (by_start rules included)

| phase | action | rule | v34 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| opening | build Small Indigo Plant | bias +0.3 | 0.82 | 0.70 | +1.3 | **dropped** |
| opening | plant Quarry | bias -0.4 | 0.50 | 0.33 | -1.3 | **ignored** |
| middle | build Large Indigo Plant | bias +0.3 | 0.57 | 0.40 | +1.6 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.03 | 0.05 | +0.6 | **dropped** |
| middle | build Hospice | bias +0.3 | 0.25 | 0.28 | -0.3 | **dropped** |

## Seats that start with corn (by_start rules included)

| phase | action | rule | v34 | v29 | z | verdict |
|---|---|---|---|---|---|---|
| middle | build Hospice | bias +0.3 | 0.25 | 0.23 | +0.3 | **dropped** |
| middle | build Wharf | bias -0.6 | 0.07 | 0.05 | -0.5 | **dropped** |

Summary (all groups): followed 0, weak 0, ignored 1, rare 0, indirect 0, dropped 8


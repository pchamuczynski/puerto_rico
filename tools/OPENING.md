# Opening guide: 4 players, rounds 1 and 2

How to play the first two rounds from each seat, for the 4-player game of this engine (no 5-player or
3-player rules). Two sources:

1. **The World Champion search (level 6, strategy v59), asked directly.** For round 1 it scored every role
   in every possible situation: for each seat, every sequence of roles the players before it could have
   taken (1 + 7 + 42 + 210 = 260 situations), each on 3 different plantation deals. For round 2 it scored
   1200 sampled positions (300 per seat).
2. **2000 recorded World Champion games** (series 3), for how often a choice won.

Numbers in brackets are how much worse a role is than the best one, in the search's victory-point
estimate. Differences under about 0.5 are ties, and under 1.0 close calls: each situation was searched on
only 3 deals.

## The seats

| Seat | Starts with | Round 1 picks | Round 2 picks | Win rate (2000 games) |
|---|---|---|---|---|
| 1 (governor) | indigo, 3 doubloons | 1st | 4th | 21.5% |
| 2 | indigo, 3 doubloons | 2nd | 1st (governor) | 22.4% |
| 3 | corn, 3 doubloons | 3rd | 2nd | 27.8% |
| 4 | corn, 3 doubloons | 4th | 3rd | 28.3% |

Corn seats win more: corn can be shipped and sold without any building, and seats 3–4 see what the
others did before they choose. In every round 3 of the 7 roles stay untaken and get a doubloon each, so
in round 2 three roles carry +1 doubloon.

## What to do with each role in the opening

- **Settler:** take the **quarry** (whoever took Settler in round 1 took the quarry in every game). In
  round 2 a quarry is still best; seat 3 taking sugar as Settler in round 2 won only 15%, against 36% for
  a quarry.
- **A plantation when someone else is the Settler:**
  - Indigo seats: coffee, tobacco or corn; never sugar (seat 1 with sugar won 10%).
  - Corn seats: indigo, to pair with a Small Indigo Plant (seat 3: 32% win), or coffee; avoid sugar.
- **Builder in round 1:** **Small Market**, from every seat. Seat 4 sometimes took a Large Sugar Mill and
  won 17%, against 27% with the Small Market.
- **Building as a non-builder in round 1:** Small Market (indigo seats) or Small Indigo Plant (corn seats).
  Small Market wins slightly more for the corn seats too (30–31% vs 26–28%).
- **Building in round 2:** Small Indigo Plant, if you have none yet, or a Small Sugar Mill only with a
  sugar plantation. Avoid the Large Sugar Mill (14–24% win) and the Large Market in round 2.
- **Prospector:** in round 1 it is just 1 doubloon. It is still often the best pick for the later seats,
  because the roles that are left would mostly help the players after you.

## Round 1

### Seat 1 (governor, picks first)

**Settler**, then Builder (−1.2), then Craftsman (−1.9). Take the quarry.

The bots took Builder in 45% of games and Settler in 22%, but Settler won more: 27% vs 21%. Builder only
gets you a Small Market one doubloon cheaper, while Settler gives you the quarry, which no one else can
take this round.

### Seat 2

| Already taken | Best | 2nd | 3rd |
|---|---|---|---|
| Builder | **Settler** | Prospector (-0.6) | Mayor (-1.1) |
| Captain | **Settler** | Prospector (-1.0) | Builder (-1.5) |
| Craftsman | **Settler** | Prospector (-1.9) | Captain (-3.2) |
| Mayor | **Settler** | Prospector (-0.3) | Builder (-2.2) |
| Prospector | **Settler** | Builder (-1.4) | Trader (-3.4) |
| Settler | **Prospector** | Mayor (-0.2) | Captain (-0.5) |
| Trader | **Settler** | Prospector (-0.5) | Builder (-2.0) |

### Seat 3

| Already taken | Best | 2nd | 3rd |
|---|---|---|---|
| Builder, Captain | **Mayor** | Trader (-0.5) | Prospector (-0.5) |
| Builder, Craftsman | **Mayor** | Prospector (-1.1) | Trader (-1.3) |
| Builder, Mayor | **Craftsman** | Settler (-0.7) | Captain (-1.5) |
| Builder, Prospector | **Mayor** | Trader (-1.4) | Captain (-1.5) |
| Builder, Settler | **Mayor** | Prospector (-3.8) | Trader (-3.8) |
| Builder, Trader | **Mayor** | Prospector (-1.0) | Captain (-1.2) |
| Captain, Craftsman | **Prospector** | Settler (-2.4) | Trader (-3.0) |
| Captain, Mayor | **Prospector** | Trader (-3.1) | Craftsman (-3.2) |
| Captain, Prospector | **Mayor** | Settler (-0.1) | Trader (-1.0) |
| Captain, Settler | **Prospector** | Trader (-1.6) | Mayor (-1.7) |
| Captain, Trader | **Prospector** | Mayor (-0.7) | Settler (-1.6) |
| Craftsman, Mayor | **Prospector** | Captain (-1.9) | Settler (-2.9) |
| Craftsman, Prospector | **Mayor** | Settler (-1.1) | Captain (-1.4) |
| Craftsman, Settler | **Prospector** | Mayor (-1.6) | Builder (-1.9) |
| Craftsman, Trader | **Prospector** | Settler (-2.1) | Mayor (-2.2) |
| Mayor, Prospector | **Craftsman** | Builder (-1.2) | Captain (-1.5) |
| Mayor, Settler | **Builder** | Prospector (-0.8) | Craftsman (-1.0) |
| Mayor, Trader | **Prospector** | Craftsman (-2.6) | Captain (-2.6) |
| Prospector, Settler | **Mayor** | Craftsman (-0.3) | Captain (-0.4) |
| Prospector, Trader | **Mayor** | Settler (-0.4) | Craftsman (-1.5) |
| Settler, Trader | **Prospector** | Craftsman (-1.6) | Captain (-1.6) |

### Seat 4

| Already taken | Best | 2nd | 3rd |
|---|---|---|---|
| Builder, Captain, Craftsman | **Mayor** | Prospector (-1.0) | Settler (-1.1) |
| Builder, Captain, Mayor | **Craftsman** | Prospector (-0.6) | Settler (-1.5) |
| Builder, Captain, Prospector | **Mayor** | Settler (-1.0) | Trader (-1.4) |
| Builder, Captain, Settler | **Mayor** | Prospector (-2.2) | Trader (-2.9) |
| Builder, Captain, Trader | **Mayor** | Settler (-1.0) | Prospector (-1.3) |
| Builder, Craftsman, Mayor | **Prospector** | Captain (-0.4) | Settler (-0.7) |
| Builder, Craftsman, Prospector | **Mayor** | Settler (-0.0) | Captain (-1.1) |
| Builder, Craftsman, Settler | **Mayor** | Prospector (-2.5) | Captain (-3.2) |
| Builder, Craftsman, Trader | **Mayor** | Settler (-0.3) | Prospector (-1.1) |
| Builder, Mayor, Prospector | **Craftsman** | Settler (-1.1) | Trader (-1.3) |
| Builder, Mayor, Settler | **Craftsman** | Prospector (-0.9) | Captain (-1.3) |
| Builder, Mayor, Trader | **Craftsman** | Prospector (-1.1) | Settler (-1.9) |
| Builder, Prospector, Settler | **Mayor** | Captain (-2.8) | Craftsman (-3.0) |
| Builder, Prospector, Trader | **Mayor** | Settler (-0.9) | Captain (-1.5) |
| Builder, Settler, Trader | **Mayor** | Prospector (-2.8) | Captain (-2.9) |
| Captain, Craftsman, Mayor | **Prospector** | Settler (-0.4) | Trader (-1.7) |
| Captain, Craftsman, Prospector | **Settler** | Mayor (-1.0) | Trader (-1.2) |
| Captain, Craftsman, Settler | **Prospector** | Mayor (-0.5) | Builder (-1.9) |
| Captain, Craftsman, Trader | **Prospector** | Settler (-1.5) | Mayor (-2.7) |
| Captain, Mayor, Prospector | **Settler** | Craftsman (-0.1) | Builder (-0.5) |
| Captain, Mayor, Settler | **Prospector** | Builder (-1.2) | Craftsman (-1.9) |
| Captain, Mayor, Trader | **Prospector** | Settler (-0.4) | Builder (-1.7) |
| Captain, Prospector, Settler | **Mayor** | Builder (-1.1) | Craftsman (-1.3) |
| Captain, Prospector, Trader | **Settler** | Mayor (-0.6) | Craftsman (-1.2) |
| Captain, Settler, Trader | **Prospector** | Mayor (-0.9) | Builder (-1.7) |
| Craftsman, Mayor, Prospector | **Settler** | Builder (-1.0) | Trader (-1.4) |
| Craftsman, Mayor, Settler | **Prospector** | Builder (-0.4) | Captain (-1.1) |
| Craftsman, Mayor, Trader | **Prospector** | Settler (-0.3) | Captain (-1.9) |
| Craftsman, Prospector, Settler | **Mayor** | Trader (-1.3) | Captain (-1.3) |
| Craftsman, Prospector, Trader | **Settler** | Mayor (-1.1) | Captain (-1.6) |
| Craftsman, Settler, Trader | **Prospector** | Mayor (-0.7) | Builder (-1.9) |
| Mayor, Prospector, Settler | **Builder** | Craftsman (-0.9) | Captain (-1.5) |
| Mayor, Prospector, Trader | **Settler** | Craftsman (-0.1) | Builder (-1.3) |
| Mayor, Settler, Trader | **Prospector** | Builder (-1.4) | Craftsman (-1.8) |
| Prospector, Settler, Trader | **Mayor** | Builder (-0.8) | Craftsman (-1.4) |

**In short:**
- **Seat 2:** take Settler if it's still there. If seat 1 took it, take Prospector or Mayor (a tie).
- **Seat 3:** Mayor when the Builder is gone; Prospector when the Mayor or Captain is gone. Craftsman
  when both Builder and Mayor are gone; Builder when Mayor and Settler are gone.
- **Seat 4:** usually Mayor; Prospector or Settler when the Mayor is gone; Craftsman when Builder and
  Mayor are both gone.

**Order sometimes matters.** For 23 of the 260 sequences, *who* took a role changes the answer by 1 VP
or more. These rest on only 3 deals each, but the biggest effects are:
- **Seat 4, Settler taken first (by seat 1), then:**
  - Craftsman and Prospector: Builder (+2.7 over Mayor).
  - Mayor and Craftsman: Builder (+2.6 over Prospector).
  - Prospector and Craftsman: Trader (+2.8 over Mayor).
- **Seat 4, Builder > Settler > Captain:** Prospector (+2.1 over Mayor).

## Round 2

Order: seat 2 (the new governor), seat 3, seat 4, seat 1. Three roles carry a doubloon, and that changes
most of the decisions. The table shows, for each role that is still available, how often it was the
search's best choice, without and with a doubloon on it.

| Role | Seat 2 (1st) | Seat 3 (2nd) | Seat 4 (3rd) | Seat 1 (4th) |
|---|---|---|---|---|
| Builder | 17% / **54%** | 3% / **78%** | 8% / **67%** | **47%** / **86%** |
| Mayor | 15% / **73%** | 9% / 46% | 22% / **86%** | 36% / 43% |
| Prospector | 0% / **55%** | 0% / **52%** | 2% / **53%** | 13% / **53%** |
| Craftsman | 0% / 13% | 7% / 49% | 12% / 36% | 4% / 24% |
| Trader | 0% / 2% | 0% / 17% | 0% / 11% | 0% / 13% |
| Captain | 1% / 7% | 0% / 1% | 1% / 16% | 1% / 20% |
| Settler | 3% / – | 3% / – | 6% / – | 12% / – |

(– = almost never left with a doubloon.)

**Rules for round 2:**
1. **Builder or Mayor with a doubloon on it: take it.** A Builder with a doubloon is best in 54–86% of positions
   in every seat; a Mayor with a doubloon in 43–86%.
2. **Prospector with a doubloon** (2 doubloons for nothing) is the safe default when no Builder or Mayor
   carries one. It was the best choice in about half of such positions, and in 36% of all round-2
   positions. The search judges positions by money, and money is worth most in rounds 1–4.
3. **Builder without a doubloon** is good when you have no buildings yet and 3+ doubloons or a quarry.
   When the search preferred Builder, the player had on average 0.6 buildings, 2.7 doubloons and a 38%
   chance of a quarry.
4. **Mayor without a doubloon:** when you have empty buildings or plantations to fill (on average 1.3
   buildings and little money: 1.7). Most attractive for seat 1, picking last.
5. **Craftsman:** only if it carries a doubloon and you can produce at least one good. The search chose it
   only when the player could produce (98%); it is best in 36–49% of positions for seats 3–4.
6. **Trader:** only with a doubloon and a good to sell; best with a Small Market (76% of the cases where
   the search chose it).
7. **Captain and Settler are rarely right in round 2.** Settler without the quarry advantage is only
   worth it for seat 1 (12%), and Captain only with a doubloon (16–20% for seats 4 and 1).

## Caveats

- The search assumes opponents who play like the v59 bot. Against people who, for example, never take the
  Prospector, the doubloons pile up elsewhere and rule 2 applies to other roles.
- The round-2 positions were sampled with deliberately varied round-1 play (35% random moves), so they
  include more unusual positions than real games.
- The search values are estimates of victory points relative to the opponents, from simulated play to
  two rounds ahead; they are not exact.

# Exhaustion of automorphisms at orders 10 and 14 (supports Lemma res:G7:3)

Moved from the draft section G.7, "Exhaustion and verification". The run(size,1) calls test idempotent Latin tables of sizes 2-7 without symmetry (used for Lemma res:H:closed).

We describe the finite exhaustion in terms of orbits of cells. In `run(size,length)`, `length` is $1$ for the auxiliary fixed-set tests or $d$ otherwise. The array `rotate` lists powers of the indicated permutation. `order` as an entry means undefined; the extra row and column as well as the extra inverse row stay undefined. For each row `inverse[row][value]` is the column containing `value` if present. Row and column masks record \emph{unused} values.

`visit` inspects one representative per cell orbit: any moving row can be shifted uniquely to the first row of its cycle; in a fixed row, take the first column of each cycle, with the fixed diagonal already filled. For period one it inspects all cells. It selects a blank representative with the fewest available values and tries every value in the intersection of the two masks. Such an assignment and its translates do not clash: availability translates by symmetry, and the orbit uses distinct rows and columns unless one is fixed. In a fixed row or column the output cannot be the fixed point, already on its diagonal, hence the translated outputs there are distinct as well. `change` toggles the masks and sets or clears these entries. The fixed diagonal is entered separately in the one-fixed-point case.

It remains to justify every associativity prune. `legal` is only called on an off-diagonal assignment $(r,c)\mapsto v$. For the variable `other` equal to $u$, its four comparisons respectively test associativity at

\[(r,c,u),\quad (u,r,c),\quad (u,T_u^{-1}(r),c),\quad (r,u,T_u^{-1}(c)),
\qquad T_u(w)=T(u,w).}\]

In the last two comparisons an undefined inverse cannot give equality to the defined value $v$; in the first two, a guard requires a defined common value. In the third comparison the left side is $T(r,c)$ and in the fourth the right side is $T(r,c)$. None can be a constant triple, because each uses an off-diagonal product. Thus every rejection forbids a genuine violation whose cells are all assigned. Conversely, completeness of these prunes is not needed: the program would stop with `completion` even for a surviving full assignment with an undetected violation. Every valid table must reach such a leaf. The search terminates since each recursive descent fills one previously blank orbit.

The enumeration `G7/automorphisms.c` includes the auxiliary fixed-set tests.

The output (size, period, number of visits including the root) is

```
2 1 1
3 1 5
4 1 13
5 1 259
6 1 9290
7 1 2553343
10 5 5193
14 7 16339074
10 3 19169663
```

No branch extends to a completion. An independent enumeration of the last three cases gives the same result. In that enumeration we mark cell orbits explicitly, try symbols in descending order, impose the two-cycle normalization only upon selecting the relevant cell, and after every insertion scan all triples with a representative first input. The first exhaustion alone proves Lemma~\ref{res:G7:3}.

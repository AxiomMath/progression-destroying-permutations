# Search notes for partial operations (supports Lemmas res:H2:1 and res:H2:4)

## H2/small_subsets.c (Lemma res:H2:1)

By idempotence $S\subseteq S*S$. To test $|S*S|\le k+1$, use $S=\{0,\ldots,k-1\}$ and the additional symbol $k$ (possibly unused). Search arrays with diagonal fixed, no repetition in any row or column, and no nonconstant associative triple for which the four cells all have arguments in $S$. In particular, two equal \emph{final} values $k$ are a violation; an \emph{intermediate} $k$ makes the test unavailable. No conditions on ambient rows outside $S$ are imposed.

Normalize only by simultaneous relabeling of $S$ fixing $0$. On $S\setminus\{0\}$ the first row is an injection to $(S\setminus\{0\})\cup\{k\}$ without fixed points: the diagonal uses $0$ in this row and uses $j$ in column $j$. Thus there are disjoint cycles of lengths at least two, and possibly a single directed path ending at $k$. Indeed, every internal vertex has one outgoing and at most one incoming edge. Number the path first in forward order, then the cycles in nondecreasing lengths in cyclic order. `partition` enumerates these lists after the choice of path length. This covers all possibilities, not necessarily uniquely up to isomorphism of the entire array.

After the first row and diagonal choose a cell with a smallest available symbol set, trying each symbol in the intersection of its remaining row and column masks. For an insertion $T(r,c)=v$ let $I_d(w)$ be the column of $w$ in row $d$ when present. The four comparisons in `valid` reject an equality on the triples

\[(r,c,d),\quad(d,r,c),\quad(d,I_d(r),c),\quad(r,d,I_d(c)),}\]

respectively. In the last two cases one side is already $v$. Every rejection uses an off-diagonal entry and thus a nonconstant triple. Undefined entries and inverses are $k+1$; the entire extra rows and columns at $k,k+1$ remain undefined. This implements precisely the defined-product convention, including when an insertion completes multiple roles. Conversely, every newly completed violation uses an insertion in one of the four roles. The initialized cells alone cannot give a violation: if the middle argument is nonzero then its product with the last argument is initially defined only on the diagonal, and if it is zero then the first argument must also be zero. In an idempotent partial Latin table $x=y$ or $y=z$ in a defined associative triple forces a constant triple by cancellation (e.g. $x=y$ gives $x*z=x*(x*z)$, hence $z=x*z$ and $x=z$).

At completion each row or column has one unused symbol. Since $k$ occurs at most once per row and column, the outside entries can be replaced as stated exactly if the two unused masks at every such cell coincide. The program `H2/small_subsets.c` prints $k$, roots, recursive calls, surviving arrays, fillable survivors, then the histogram of survivors by number of outside entries, starting at zero. Counts refer to the normalized searches, not isomorphism classes.

```
3 2 20 5 5 : 0 0 4 1
4 3 90 1 1 : 0 0 0 0 1
5 5 3752 0 0 : 0 0 0 0 0 0
6 7 386513 0 0 : 0 0 0 0 0 0 0
7 11 325644896 158 0 : 0 0 0 0 0 0 51 107
```

Both certificates are deterministic and exhaust the specified ranges. With $32$-bit integers in the first calculation, $k+1\le8$, shifts are by at most eight, recursion fills at most $49$ cells, and counters are 64-bit.

## H2/abelian_bases.c (Lemma res:H2:4)

Translation invariance on an additive group gives exactly the displayed form by translating the first argument to zero. Rows and columns are permutations precisely under the two permutation conditions, by writing a column output as $y+(P(d)-d)$. The program `H2/abelian_bases.c` enumerates the nonzero $P(d)$ in increasing argument order, checking remaining value and difference masks. In the field cases the two slopes cannot be $0$ or $1$ since both nonzero classes are nonempty and neither permutation can repeat zero. The program enumerates every ordered pair of the other slopes and checks both permutation conditions. For order $25$ code $i+5j$ means $i+jX$ with $X^2=2$ over $\mathbb F_5$; $2$ is nonsquare there. The code for $\mathbb F_{37}$ uses ordinary residues. The addition code has digit width `base`, with one digit for cyclic groups and two for the planes.

`handle` builds the base, its inverse rows, and the four cells of each nonconstant associative triple, without replacing repeated slots by independent choices. For each mark in one row `allow` records the available columns of a second row after checking Lemma~\ref{res:H2:3} in \emph{both} orders, omitting diagonal marks. The same-row mask is zero by static initialization and is never written. There are two separate searches:

- If there is any base violation, `cover` takes the first uncovered four-cell list and tries each available slot as a new mark. Descending intersects every row domain with the new pair restrictions, so this also removes the used row. The earlier lists stay covered. A feasible set of internal marks could always be followed by choosing one of its marks at the selected list. No requirement to mark all rows is imposed. An empty residual list collection would count a leaf even if the marks had no completion. There are \emph{no} such leaves. Duplicate branches do not affect this implication.
- If there are no base violations, `visit` instead seeks a \emph{full} transversal, taking a remaining row of minimum domain size, branching on each available column and intersecting all other remaining domains as before. An empty domain prunes. Only at $37$ is the mark of row zero restricted to columns $1,2$. Multiplication of the field by any nonzero square is a simultaneous automorphism of $H$, so this is legitimate: $2$ is nonsquare ($2^{18}\equiv-1\pmod {37}$, whereas a nonzero square has eighteenth power $1$), and the two representatives cover all nonzero columns. No invariance of the marks is assumed. At each full assignment all columns and outputs are distinct by the pair test. `visit` moves the old entries to the boundary, tests the complete MNQ predicate by `check` on all ordered triples with early exit on failure, then restores the base. A success would print a witness and terminate. No success occurred.

Here are the outputs: order, digit width, Latin bases, MNQ bases, `cover` visits, `cover` leaves, `visit` visits, full assignments checked. The two visit counts include roots. In particular the 96 full assignments at $25$ passed the pair filter but \emph{not} the extended-table check.

```
9 3 249 6 2588 0 54 0
9 9 225 0 2101 0 0 0
11 11 3441 0 36990 0 0 0
13 13 79259 10 988163 0 373 0
25 5 133 32 3378 0 1352369 96
37 37 307 22 47370 0 500257659 0
```

The largest size is $37$, hence at most $37^3=50653$ four-cell lists, at most $37$ descents in either mark search, boundary index at most $37$ and mask shifts by at most $37$. Bit scans are only called on nonzero masks. Counters are 64-bit and never used for pruning.

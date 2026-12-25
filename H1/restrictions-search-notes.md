# Search notes for anti-automorphisms, punctured joins and label layouts (supports Lemmas res:H1:2, res:H1:5, res:H1:6)

## H1/anti_automorphisms.c (Lemma res:H1:2)

The finite exhaustion `H1/anti_automorphisms.c` uses the five roots of Lemma~\ref{res:H1:1}. It stores the original table $T$, not $C$, and preassigns the idempotent diagonal and the remaining $h_x$. The mask `rows[x]` or `cols[x]` contains the unused symbols there. The two cells of an unfilled orbit have indices $(x,s(u)),(u,s(x))$ with $x\ne u$. Inserting $v,s(v)$ in them is legal for Latin cancellation precisely when $v$ is available at the first cell: transpose followed by $s$ on both indices and the output exchanges row and column restrictions. The two rows and two columns are distinct. This also proves by induction that the XOR mask updates and the inverse row table are valid. The roots are Latin partial tables: the moved $h_x$ are fixed symbols, distinct from both moved indices, in different rows and columns.

First, if any empty orbit has no available symbol, return. Otherwise, while some fixed symbol is still missing from some row, take the first such row $x$ and the first missing fixed symbol $v$ there. In $C$ it must be matched with a row $u$ also missing $v$, and $u>x$ since all earlier rows already have all fixed symbols and the diagonal is full. Try all such unfilled pairs. When there is no missing fixed symbol, select an empty orbit with fewest available symbols and try all available moved symbols. A full table stops the program with `leaf` even if some violations escaped detection.

For pruning, write $I_x(v)$ for the column of $v$ in row $x$. After inserting $T(r,c)=v$ and its mate, `valid` rejects only upon finding one of the following equalities with defined products, for some $d$:

\[\begin{aligned}
 T(v,d)&=T(r,T(c,d)),&T(d,v)&=T(T(d,r),c),\\
 T(d,T(I_d(r),c))&=v,& T(T(r,d),I_d(c))&=v.
\end{aligned}}\]

These witness associativity respectively on $(r,c,d),(d,r,c),(d,I_d(r),c),(r,d,I_d(c))$. Each uses an off-diagonal cell $(r,c)$, so the triple cannot be constant. Undefined entries and inverses use index $10$, whose row and column are permanently undefined; the first two comparisons guard against two undefined values. It is immaterial whether multiple roles use newly assigned cells. No valid completion can be lost, and each descent fills an empty orbit.

The program exhausted all five roots without a leaf. The second column counts recursive visits including each root, $20,387,423$ in total:

```
000123 146684
010203 148509
01111111 9206244
00011111 4326456
01010111 6559530
```

This proves the restricted exclusion.

## H1/punctured_joins.c (Lemma res:H1:5)

For $N=16,20$ use $\mathbb Z/(N/2)\times\mathbb Z/2$, encoded by $a+(N/2)b$, and $u*v=u+P(v-u)$ with the respective permutation arrays in `main` of `H1/punctured_joins.c`. These are the `host16` and `twenty` seeds of Section~\ref{aux:G3} and Section~\ref{aux:G6}. The calculation rechecks the hosts directly. Translations are automorphisms by the formula, so it suffices to puncture at zero. Passing to the opposite interchanges $L,R$ and inverts $T$, multiplying the sets $H,S$ by $\epsilon$ (for $S$ substitute $x=T(u)$ in the opposite definition). This preserves both cardinalities.

This program is the full mask exhaustion. For $q=N-1$ it tries all $b$-subsets $M$ of nonzero residues, testing coordinates $A$ on the puncture with

\[A(Lu)-A(u)\in M,\qquad A(Ru)-A(u)\in\epsilon M.}\]

This detects $|H|\le b$, since a smaller support can be padded. Coordinates can be translated to set $A(1)=0$: differences do not change, and all signed sums shift by the same amount. Initially every vertex has every coordinate, so vertex $1$ is chosen first. Subsequently every unassigned vertex has a nonzero domain on entry, and zero denotes an assigned vertex. For the chosen vertex value $v$, the four neighbor slots $L,R,L^{-1},R^{-1}$ receive intersections with $v+M,v+\epsilon M,v-M,v-\epsilon M$ respectively. A newly empty domain rejects the branch. Repeated neighbors receive all the restrictions unless rejection already follows. Neither permutation has loops. An already assigned neighbor needs no update because its edge was processed when it was assigned. `unused` enforces injectivity. Thus every leaf is a bijection satisfying the tests and every normalized solution for the mask is reached. Slot four (zero-based) stores $T$. The minimum over an empty leaf set is encoded by $q+1$.

Output columns are $N,\epsilon,b$, masks, visits, leaves (counted with their masks), and minimum $|S|$ or the empty sentinel:

```
16 1 4 1001 46834 0 16
20 1 5 8568 632070 0 20
20 1 6 18564 12625668 72 11
16 -1 4 1001 20770 0 16
20 -1 5 8568 723132 0 20
20 -1 6 18564 14298912 270 9
```

At $q=15$ three disjoint supports of size at least five cannot fit among fourteen nonzero residues. At $q=19$ all three must have size exactly six by the bound-five runs and disjointness in eighteen nonzero residues. At least one sign is positive, so its $|S|$ is at least eleven, whereas either other $|S|$ is at least nine. This contradicts Lemma~\ref{res:H1:3}. Lemma~\ref{res:H1:4} applies to $19$, not to $15$.

## H1/label_layouts.py (Lemma res:H1:6)

The program `H1/label_layouts.py` enumerates the rows in order, imposing permutation rows, the prescribed diagonal, avoidance of future diagonal conflicts and distinctness from earlier rows in every column. It then enumerates all allowed $A$. Thus no quotient by a change of labels is used. The assertion counts ordered triples with the properties above for \emph{each} layout.

The output (labels, layouts) was `3 2` and `5 72`.

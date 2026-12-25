# The enumeration for the six escaping entries (supports Lemma res:H4:3)

Moved from the draft H.4 (Lemma res:H4:3 and the text after it) and from B.3. The three cases are named by codes: code = 5 * (row of second cell) + (its column): 5 = two-cycle (0,1),(1,0); 7 = directed path (0,1),(1,2); 13 = disjoint edges (0,1),(2,3).

1. Initialize the diagonal and two occurrences of $5$. These alone have no violation: an off-diagonal first inner product gives $5$ with left outer evaluation possible only at $z=5$, in which case $T(y,5)$ is absent. The other inner product is handled in reverse order. If both inner products are diagonal, the triple is constant.
2. `begin` scans $S^2$, skipping filled cells. Besides unused internal values it offers only the next singleton and requires all four by the end. `least` checks both choices of transposition and all $5!$ permutations, discarding a comparison if it does not preserve the two positions. Here `perm` maps new indices to old, `back` is the inverse on internal values and fixes $5$. Thus the two passes in `least` implement precisely Lemma~\ref{res:H4:2}.
3. For each pivot column $c$ from $6$ through $9$, first fill $S\times U$ without choosing $r$. Reserve $5$ in column $c$ (bit $32$), and give that column quota two for values in $S$, the other columns quota one. At depth $25$ the absence of bit $32$ in column $c$ signals that the pivot has not yet been entered. Try each of the other three singleton indices as $r$, place $5$ there in column $c$, and raise the quota in row $r$ of $U\times S$ to two. The cell and value are free: row $r$ has only its diagonal so far, and the column reservation excluded $5$. The recursive call at the same depth now sees bit $32$ present. Fill $U\times S$ and stop with an error if it is ever completed.
4. In each cross block, call the lines indexed by $S$ the inner lines (rows in the first block, columns in the second), and the perpendicular lines indexed by $U$ the outer lines. Each inner line must contain all symbols absent from its part in $S^2$, because its full length ten is defined. Summed over the five inner lines, the number of missing $S$ symbols initially is $25-19=6$. For the first six assignments of the block, choose a missing pair (inner line, $S$ symbol) with the fewest possible outer indices, trying every such index. Each choice requires an empty cell, no duplicate on the outer line and positive residual quota. Each consumes one quota unit, so all six units are used. The remaining nineteen cells must have values in $U$. Select an empty cell with fewest possible values and try them all, respecting both used-value masks and the reservation. Masks $31,992$ represent $S,U$, respectively. An empty candidate set for any required choice is fatal. Ties are resolved by the first minimum in the displayed loops. These rules only select a branching order or apply necessary conditions.
5. `put` maintains the grid, partial row inverse $I_i(v)$ and row and column masks. All additions are at free positions with unused values in their two lines, so toggling restores masks on removal. Quotas are likewise restored. The sentinel $10$ denotes undefined, including the permanent extra row and column. For a new off-diagonal entry $T(i,j)=v$, `fast` tests the four ordered triples

\[(i,j,t),\qquad(t,i,j),\qquad(t,I_t(i),j),\qquad(i,t,I_t(j))}\]

for each $t$. In the first two the new cell is the left or right inner product. In the third $T(t,I_t(i))=i$ so the new cell gives the left outer product; in the fourth $T(t,I_t(j))=j$ so it gives the right outer product. These exhaust all roles of a last-inserted cell, even if it appears several times. Each defined comparison uses an off-diagonal cell, so cannot be a constant triple. Undefined lookups propagate the sentinel, and two undefined values are never treated as a match. A detected violation persists in every extension.

The program `H4/seq.c` performs this enumeration, and its `AUDIT` check is additional to the exhaustive search.

We exhaust the three indicated cases at order ten. Each enumeration is deterministic and has no node cutoff. We use $32$-bit integers for the entries and $64$-bit integers for the long counts, and `H4/run.sh` compiles and runs the three cases.

The first output line is code, `blocks` (completed $S^2$ before the least-pattern check), `kept` (after it), `before` (completed $S\times U$ before inserting the pivot), then $C_0,\ldots,C_{50}$ where $C_j$ counts visits with $j$ cross cells assigned, counting depth $25$ \emph{only after} a successful pivot. Selected entries:

\begin{center}\begin{adjustbox}{max width=.98\linewidth}\begin{tabular}{lllllllllll}\hline
code & blocks & kept & before & $C_0$ & $C_6$ & $C_{25}$ & $C_{31}$ & $C_{45}$ & $C_{46}$ & $C_{50}$ \\\hline
5 & 38160 & 1640 & 889 & 6560 & 840687 & 1893 & 45209 & 2 & 0 & 0 \\
7 & 56116 & 14047 & 11502 & 56188 & 7208170 & 24294 & 479979 & 1 & 0 & 0 \\
13 & 68772 & 17306 & 15369 & 69224 & 8745360 & 32392 & 537662 & 2 & 0 & 0 \\\hline\end{tabular}\end{adjustbox}\end{center}

The $32{,}993$ retained patterns give $58{,}579$ successful pivot insertions after the first cross block. No path reaches depth $46$, whereas the normal forms and the coverage argument above give a path to depth $50$ for every partial table satisfying the hypotheses.
\end{proof}

The second output line gives the number of insertion trials compared with a direct ordered-triple scan, then the number accepted among those trials. The comparison covers every `valid` call during $S^2$ generation, every pivot trial, every trial in $U\times S$, and every trial in $S\times U$ for the first ten retained patterns of each code. It does not test the fixed initial cells separately or independently regenerate the search tree. The outputs were:

```
test 4067300 2701184
test 11011473 6733321
test 12609560 7684870
```

The two tests give the same answer in every case. As a separate input check, the following rows form an idempotent Latin table, \emph{not} an MNQ:

```
0312769548 5149803267 4621370895 2403185976 1037498652
3860957421 8975216034 6298541703 9754632180 7586024319
```

Checking each row and column against the ten digits and reading the first five rows and columns gives leaks $(i,j,T(i,j))$ equal to $(0,4,7),(1,0,5),(1,3,9),(1,4,8),(2,1,6),(4,3,7)$. The complementary pivot is $(5,6,7)$. This illustrates why the six cells need not occupy distinct lines. A direct scan over $0\le x,y,z<10$ skipping only $x=y=z$ gives $94$ equalities; for example $(2,3,2)$ gives $T(T(2,3),2)=T(1,2)=4=T(2,0)=T(2,T(3,2))$.

## From draft B.3

For the enumeration in Sections~\ref{part:H4:1}--\ref{part:H4:2}, normalize
$S=\{0,1,2,3,4\}$ and $d=5$. Regard the two positions of $5$ in $S^2$
as directed edges from row to column. Neither is a loop, and their
sources are distinct, as are their targets. Up to relabelling they form
a two-cycle, a directed path or two disjoint edges (codes $5,7,13$,
respectively). The three exhaustive searches together
retained $32\,993$ patterns.
After filling the first cross block they made $58\,579$ successful pivot
insertions. Depth counts assigned cross cells, with depth $25$ recorded
only after insertion of the pivot. By the coverage argument in that
section a full assignment of the two cross blocks would reach depth $50$.
No path reached depth $46$. The additional direct insertion tests check
individual steps, without repeating the entire search. The Latin square

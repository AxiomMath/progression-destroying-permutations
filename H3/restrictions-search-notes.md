# Search notes for five-sets, closed families and packets (supports Lemmas res:H3:1, res:H3:2, res:H3:5)

## H3/half.c and H3/direct.c (Lemma res:H3:1)

There are two finite verifications. The first, `H3/half.c`, fills the four blocks $S^2,S\times U,U\times S,U^2$ in that order, beginning with the whole diagonal. It enforces the preceding conditions, row and column injectivity and the following incremental test. For a new off-diagonal entry $T(r,c)=v$ write $I_d(w)$ for the column of $w$ in row $d$. The four comparisons in `valid` detect associative triples

\[(r,c,d),\quad(d,r,c),\quad(d,I_d(r),c),\quad(r,d,I_d(c)).}\]

For example in the third comparison the left side is $T(r,c)$, and in the fourth the right side is $T(r,c)$. Undefined arguments, inverse lookups and values use $10$ with permanently undefined extra row and column. Only defined equalities reject. Each comparison uses the new off-diagonal entry, so is nonconstant; every newly defined violation has at least one of these four roles, even if several coincide. Entries and masks are restored on backtracking. `defect[0]` counts outside entries placed in $S^2$; only indices $5$ through $9$ of `defect` and `extra` are used to cap the cross-block counts. A missing required cross-block occurrence need not be tested: allowing extra branches is safe for exclusion. Every permitted value is tried.

The second verification, `H3/direct.c`, uses no inverse table or incremental word detection. It recomputes forbidden Latin values from the grid, checks all triples directly after each insertion in $S^2$ and after each row in the two cross blocks, and stops at the end of the \emph{third} block. For $S^2$ it further keeps just the lexicographically least array after identifying all outside outputs with a single marker and allowing all $5!$ simultaneous renamings of $S$. In `canonical`, `labels` maps new indices to old ones, hence the search for the inverse on outputs. The distinct outside names can always be reassigned in scan order after this change, so every possible full table has a representative. The only unused-value sentinel is $10$; the sentinel row and column stay $10$ throughout.

Both enumerations concern order $10$, and `H3/run_five_sets.sh` compiles and runs them. They are deterministic and exhaust their domains without a bound on the number of nodes. The following two rows give the respective counts, including the signed counts in the direct enumeration.

```
1 58824 33480 0 0
58824 491 343 0
```

The first line counts entrances to the four blocks and the full-table stage. The second counts $S^2$ completions before and after canonicalization, then two- and three-block completions with that normalization. Neither algorithm reaches the fourth block. This proves the lemma.

## H3/closed_families.py (Lemma res:H3:2)

A pair fails to generate exactly when it belongs to one of the proper sets. The elementary loop `H3/closed_families.py` maximizes $\sum_i\binom{a_i}{2}$ subject only to the necessary inequalities just proved, not to realizability. It gives, for family sizes starting at one and stopping before the first impossible size, $(66,72,108)$, $(120,132,198,186)$ and $(153,157,234,231,210)$. Subtract the maximum in each row from $\binom n2$; the empty family loses zero pairs.

## H3/packet.c and H3/scan.c (Lemma res:H3:5)

The programs `H3/packet.c` and `H3/scan.c` are two different complete searches of the nonaffine cases of Lemma~\ref{res:H3:4}. In the first, the order of $u$ is $0,a,-a,2a,-2a,\ldots$ up to all residues. `used` stores assigned images, `sums` assigned $d$ values. Rotating the low $p$ bits of `sums` by the argument aligns bit $v$ with sum $u+v$; the doubled word is 64-bit. The first two images are $1,0$. The only possible affine matching for this root is $v=1-u/a$, so `change` records deviation and the final affine branch is skipped. No partial packet is tested: every insertion or removal implements all of \eqref{eq:H3:4}. Distinct packets have disjoint cells and disjoint row-symbol slots by the two permutation constraints and complementary outputs.

For each new generating entry $(r,c)\mapsto v$, `bad` tests just the first and fourth roles of Lemma~\ref{res:H3:1}. Reversing a triple and applying $J$ exchanges the first with the second and the fourth with the third. This preserves the partial table and sends newly inserted entries to new entries in the same packet. Translation then puts that new entry in its generating row. The sentinel is `END`, with unused extra row and column. Diagonals are skipped: if $x=y$ or $y=z$ in an associative triple then cancellation and idempotence force all equal; if $x*y=z$, the equality gives $x*(y*z)=x*y$, forcing $y*z=y$ and hence $z=y$; the case $y*z=x$ is dual. Thus no diagonal application can participate in a nonconstant violation. In particular all pruning gives actual obstructions and the search does not require three distinct inputs.

The first enumeration groups the choices into packets.

The independent code branches in the natural order $0,1,2,\ldots,12$ with \emph{no} root inversion reduction and no prescribed zero preimage. It checks all translated cells by populating each row directly, and scans all triples with first coordinate zero in either layer (every triple has such a translate). Here $-1$ is undefined, never accepted as a common final output. The only affine case test uses the slope determined by the first two images. It is performed only on the last assignment. Either search would stop with exit code one at the first surviving full branch, before making any claim of a positive.

The first enumeration is defined for $p=13,17,19$ and the independent one for $p=13$. We count entries into the recursion at depths $0$ through $p$, accumulating the first set of totals over successive roots. At $13$ even the unpruned bound $13!\,2^{13}$ fits in an unsigned $64$-bit integer. Only the two complete enumerations for order $26$ enter the exclusion, and `H3/run_packet.sh` compiles and runs both.

At $p=13$ the roots are $2,3,4,5,6,12$. The first row gives the cumulative counts through root $12$ and the second gives the independent counts.

```
12: 6 6 6 99 1090 7816 41538 122072 173028 80468 10245 177 0 0
1 1 18 285 3509 28286 162015 456063 587087 233274 24897 321 0 0
```

The intermediate counts differ because the two enumerations use different orders and one imposes an additional normalization. Neither has a full branch. Lemma~\ref{res:H3:4} now proves the claim.

\end{proof}

At $17$ the two root classes $2,3$ have no full leaf. The classes $4,5,8,10,11,16$ remain undecided, as do all the classes $2,3,4,6,7,8,9,14,18$ at $19$. All counts and deductions use only the calculations with the full shift width.

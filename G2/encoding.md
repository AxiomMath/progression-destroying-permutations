# Encoding of the witnesses in G2/certificates.py

Supports Lemma res:G2:5 (Section 6.2). Moved from draft Section G.2.

LaTeX notation is kept as in the paper source.

## Census at the start of Section G.2 (positive list and the 82 remaining orders) (draft lines 1626-1656)

An MNQ here is an idempotent Latin operation for which $(x*y)*z=x*(y*z)$ implies $x=y=z$. All associativity tests use ordered triples and include $x=z\ne y$. We use the census of Section~\ref{aux:G1}, namely

\[U=\{2p:5\le p\le967,\ p\text{ prime}\}\setminus\{1478,1502,1726,1766,1814,1822\}.\]

We obtain examples at the following $73$ orders.

\[\begin{gathered}
346,466,478,514,562,622,634,694,706,778,802,818,\\
838,862,886,898,934,982,998,1006,1018,1042,1082,1114,\\
1126,1138,1142,1154,1174,1186,1198,1202,1214,1226,1234,1282,\\
1286,1294,1306,1318,1322,1346,1354,1366,1382,1402,1418,1438,\\
1454,1514,1522,1538,1546,1574,1594,1618,1622,1642,1646,1658,\\
1678,1706,1714,1718,1754,1762,1774,1858,1874,1882,1894,1906,\\
1934
\end{gathered}\]

We obtain no nonexistence result in this range.

The following $82$ orders remain after these constructions.

\[\begin{gathered}
10,14,22,26,34,38,46,58,62,74,82,86,\\
94,106,118,122,134,142,146,158,166,178,194,202,\\
206,214,218,226,254,262,274,278,298,302,314,326,\\
334,358,362,382,386,394,398,422,446,454,458,482,\\
502,526,538,542,554,566,586,614,626,662,674,698,\\
718,734,746,758,766,794,842,866,878,914,922,926,\\
958,974,1046,1094,1238,1262,1466,1486,1654,1838
\end{gathered}\]

The first 44 decisions by method are affine transfers. Another 29 use a common point in several copies of a smaller MNQ; this does not require an MNQ on the entire set of copy labels in the three- and five-copy cases. No search failure is used as an obstruction.

## Proof of Lemma res:G2:5 as printed in the draft (draft lines 1769-1789)

\begin{proof}

We describe the finite enumeration `G2/certificates.py` and the encoding of its witnesses.

- `tables` gives small tables as functions. Several cycle presentations come from Dr\'apal and Wanless~\cite[\S5]{DW}. We verify all tables directly. In `host`, an integer names a small table, a triple specifies a quadratic table, and a pair gives the number of blocks and the within-block recipe. The block formula compresses the data. The function `check` tests the entire resulting table for permutations in each row and column, idempotence, and equality of the two products precisely on the diagonal of the ordered triple set.
- `transfers` gives the abscissae. The width-$m$ table is unchanged, the width-$(m+1)$ table is conjugated by `perms[m]`, and `patterns` enumerates each input triple, every possible pair of intermediate outputs and the intersection of possible final outputs. For each full column, `bad` records the unique forbidden slope from each incident constant-row condition (its denominator is nonzero by Section~\ref{aux:G1}). `slopes` is only a candidate generator: for each column the first avoiding pair used is checked by `check` on the entire field operation. The selected operation has precisely the required slope form by `quadratic`.
The tail test `known` accepts the singleton and the orders
$t\ge9$ covered by Dr\'apal and Wanless~\cite[Theorem~1.1]{DW}, as in
Section~\ref{aux:G1}. For $t\ge9$ it excludes the set
$\{11,12,15,40,42,44,56,66,77,88,90,110\}$ and the two families $2p$ and
$2pr$ for odd primes $p,r$ with $p\le r<2p$ in the second family.
The test `family` recognizes these two families by trial division
up to the square root of the half-order. We also check $1\le t\le q$ and
the primality of $q$.
- In `cross` and `stars` the point numbered 0 is $\infty$; a vector lists images of $1,\ldots,q$ in that order. Three hex digits encode each unsigned entry. In `cross` the string consists of the consecutive vectors $A,B,C$; use the same maps on every ordered pair and $c=0$. `skeletons` gives the outer tables. The test verifies \eqref{eq:G2:10} and \eqref{eq:G2:11} literally. In `stars` each $(a,b)$ specifies the suffix $a\ell+b\pmod q$ at \emph{zero-based} indices $\ell$ of that vector. The string contains the equal-length prefixes concatenated in label order. `sets` computes exactly the displacements and sums by reading the row, column and symbol positions of 0. Each vector is checked to be a permutation, and the disjointness checks are those of Lemma~\ref{res:G2:4}.

The final counts are `44 14 15 73 82`; the two printed sorted lists are the positive and unresolved lists. All witnesses are fixed data, independent of how a search found them.

\end{proof}

The one-point constructions factor $n-1$ nontrivially and do not give a method for arbitrary $2p$. No exclusion of any of the 82 remaining orders follows from failure of the label tests, of a particular search for coordinates, or of an affine decomposition.

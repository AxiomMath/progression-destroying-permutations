# Census membership checks of Section B.2

Supports Lemma res:G3:6 and the proof of Theorem h:spectrum (Section 6). Moved from draft Section B.2 and the proof of Theorem th:15.

LaTeX notation is kept as in the paper source.

## Discussion of the interpolation hypotheses in the proof of Theorem th:15 (draft lines 735-739)

Apart from a fixed list, the cases left by Dr\'apal and Wanless~\cite[Theorem~1.1]{DW} are twice an odd prime and the orders $2pr$ in the stated range, which we call balanced. Theorem~\ref{res:G1:4} of Section~\ref{aux:G1} gives all orders above $1934$ and all balanced orders above $1922$. We recall why the interpolation hypotheses matter for these bounds. For every prime $q\ge401$ and even $n$ satisfying
\[
 19q+79\le n\le20q,
\]
the remainder $t=n-19q$ is odd and lies in $[79,q]$. Section~\ref{aux:G1} verifies the extra tests for these parameters, proves that the intervals cover the required large orders, and treats the smaller ranges separately. Thus the argument uses more than the existence of the constituent orders in a decomposition $n=mq+t$. The field constructions include the two-slope examples for prime $q>1503$ from Dr\'apal and Wanless~\cite[Theorems~4.3 and~4.6]{DW}. The point estimates enter through these constituents over prime fields, not through a curve estimate at a composite order.

## Cumulative table in the proof of Theorem th:15 (draft lines 751-766)

For the finite range $[9,1934]$, Appendix~\ref{sec:B} records the constructions. The two numerical columns give cumulative counts of distinct orders with constructions divided by the total numbers of orders of the indicated forms. The families are disjoint by prime factorization. The balanced count allows $p=r$, and the first row counts $18$ just once. Each increase counts only orders not covered by earlier rows.
\begin{center}
\small
\begin{tabular}{@{}lccp{.43\linewidth}@{}}
\hline
Construction & Twice prime & Balanced & New orders and sources \\
\hline
Joins & $111/161$ & $28/33$ & Sections~\ref{aux:G2} and~\ref{aux:G4} \\
Blocks & $147/161$ & $31/33$ & $36$ twice primes and $70,98,242$ in Sections~\ref{aux:G5} and~\ref{aux:G6} \\
Six further orders & $153/161$ & $31/33$ & $22,74,86,94,106,122$ in Section~\ref{aux:G7} \\
Two balanced orders & $153/161$ & $33/33$ & $30,50$ in Section~\ref{aux:G8} \\
Final three orders & $156/161$ & $33/33$ & $46,58,62$ in Section~\ref{aux:G9} \\
\hline
\end{tabular}
\end{center}
The $33$ balanced orders together with Section~\ref{aux:G1} give the full balanced assertion. Section~\ref{aux:G9} identifies the five remaining twice-prime orders by membership in the lists, not just by subtracting the counts. Order six lies outside the interval and is excluded separately in Section~\ref{aux:G7}.

## Section B.2: the order-18 table and the 2p family (draft lines 796-856)

We determine the two finite sets of orders in Theorem~\ref{th:15} by
checking membership in the construction lists. For each full table the
independent test checks the range of the entries, the permutation property
of every row and column, and idempotence. It also checks
\[
 (x*y)*z=x*(y*z)\quad\Longleftrightarrow\quad x=y=z
\]
on all ordered triples, including $x=z\ne y$.

The smallest balanced order is $18$. Two base rows, indexed by $0$ and
$9$, determine the operation: translation acts cyclically within each
of the two blocks of nine symbols. The certificate `B2/order18.py` recovers
each entry by translating the row index to its base point and translating
the output back.

There are $161$ orders $2p$ in $[9,1934]$, corresponding to the primes
$5\le p\le967$. Section~\ref{aux:G1} covers the six orders
\[
 1478,1502,1726,1766,1814,1822.
\]
The disjoint list of $73$ orders from Section~\ref{aux:G2} is
\[\begin{gathered}
346,466,478,514,562,622,634,694,706,778,802,818,\\
838,862,886,898,934,982,998,1006,1018,1042,1082,1114,\\
1126,1138,1142,1154,1174,1186,1198,1202,1214,1226,1234,1282,\\
1286,1294,1306,1318,1322,1346,1354,1366,1382,1402,1418,1438,\\
1454,1514,1522,1538,1546,1574,1594,1618,1622,1642,1646,1658,\\
1678,1706,1714,1718,1754,1762,1774,1858,1874,1882,1894,1906,\\
1934.
\end{gathered}\]
The full certificate for Lemma~\ref{res:G2:5} in Section~\ref{part:G2:3}
gives the counts $44,14,15,73,82$.
The first three counts refer to the column-specific
transfers and the two kinds of shared-point joins of Section~\ref{aux:G2}. Their sum is $73$, leaving
$82$ of the original $161$ orders after the first six are also removed.
In particular, the finite test includes $1234=9(6\cdot23-1)+1$ among the
$73$ orders.

Of the remaining $82$ orders, Section~\ref{aux:G4} covers the following
$32$:
\[\begin{gathered}
202,214,226,274,298,334,358,362,382,454,502,526,\\
538,566,586,626,698,718,746,766,866,922,926,958,\\
1046,1094,1238,1262,1466,1486,1654,1838.
\end{gathered}\]
The midpoint join of Section~\ref{aux:G2} applies to $25$ of these orders.
The other joins of Section~\ref{aux:G2} apply at $362,698,766$, and the
column-specific transfers of Section~\ref{aux:G2} apply at
$1094,1238,1262,1838$. The finite constructions use offset hosts,
shared-point joins and directly verified affine inputs, as detailed in
Section~\ref{aux:G4}, Lemmas~\ref{res:G4:1}--\ref{res:G4:3} and the
accompanying finite certificate.
The three disjoint lists now account for $6+73+32=111$ orders. Their
complement consists of the following $50$ orders:
\[\begin{gathered}
10,14,22,26,34,38,46,58,62,74,82,86,\\
94,106,118,122,134,142,146,158,166,178,194,206,\\
218,254,262,278,302,314,326,386,394,398,422,446,\\
458,482,542,554,614,662,674,734,758,794,842,878,914,974.
\end{gathered}\]

## Section B.2: membership checks and the later constructions (draft lines 881-924)

For the membership checks for both families we use Lemma~\ref{res:G3:6}
in Section~\ref{part:G3:3} and the two explicit lists in
Section~\ref{aux:G4}. Trial division gives the primes needed to form both
sets of orders and to compute their intermediate complements. In the
$2p$ family the list of $73$ agrees entry by entry with the output of
Section~\ref{aux:G2}. Intersecting each of the lists of $32$ and $50$
with the intermediate complement of size $82$ leaves it unchanged. The
two lists are disjoint and their union is that complement.

The next constructions use independent full-table certificates in
Sections~\ref{aux:G5} and~\ref{aux:G6}, with no further point count or
appeal to eventual existence. At the balanced orders $70,98,242$ the
respective checks in Section~\ref{aux:G5} examined $343\,000$, $941\,192$
and $14\,172\,488$ ordered triples. Only constant triples were associative.
In the $2p$ family Section~\ref{aux:G6} covers the following $36$ of the
$50$ remaining orders:
\[\begin{gathered}
82,118,134,142,146,158,166,178,194,206,218,254,262,278,302,314,326,386,\\
394,398,422,446,458,482,542,554,614,662,674,734,758,794,842,878,914,974.
\end{gathered}\]
The small label table in the block construction needs disjoint
transversals rather than the MNQ property. The two independent implementations of the
construction produced identical entries in every table. Every nonsingleton tail passed the
`mnq` test. At orders $82,118,134,218,254,262,302,554,974$
the tail was a singleton, so the tail test returned immediately.
The independent C check included every full table, even in these nine
cases. It verified the range, idempotence and both Latin conditions, and
found exactly $15\,404$ diagonal associations among $6\,203\,688\,944$
ordered triples, with no others.

The complement in the $2p$ family now consists of the $14$ orders
\[
 10,14,22,26,34,38,46,58,62,74,86,94,106,122.
\]
The six constructions at $22,74,86,94,106,122$ in Section~\ref{sec:10}
leave $10,14,26,34,38,46,58,62$ (Section~\ref{aux:G7}). In the balanced
family the regular-orbit constructions with fixed tails in
Section~\ref{aux:G8} settle $30$ and $50$ after $27\,000$ and $125\,000$
ordered tests, respectively. Finally, Section~\ref{aux:G9} gives a
split-coordinate prolongation at $46$ and dihedral constructions at $58$
and $62$. The respective test counts are $97\,336$, $195\,112$ and
$238\,328$. Taking the unions of the construction lists therefore leaves
no balanced orders and precisely $10,14,26,34,38$ in the $2p$ family.
The individual certificates prove existence at each order in the unions.

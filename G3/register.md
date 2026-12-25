# The register of Section G.3

Supports Lemma res:G3:6 (Section 6.3). Moved from draft Sections G.3 and B.2.

LaTeX notation is kept as in the paper source.

## Introduction to Section G.3 (draft lines 1795-1799)

An MNQ is a Latin operation $*$ with $x*x=x$ and with $(x*y)*z=x*(y*z)$ only for $x=y=z$. Triples throughout are ordered, including the case $x=z\ne y$. Write

\[B=\{2p\ge9:p\text{ odd prime}\},\qquad D=\{2pr:p,r\text{ odd primes},\ p\le r<2p\}.\]

The main result here is that any MNQ of order $s\ge 7$ can be multiplied by any integer $m\ge3$, with no upper bound on $m$. This is not an application of the product corollary used in Section~\ref{aux:G1}: here the multiplier can be larger than the known order. Thus every $2pr$ with $r\ge13$ follows from an MNQ of order $r$, not of order $2r$. The extra small case $154$ uses a different construction. We certify no negative instances.

## Corollary res:G3:4 with its list of 17 orders (draft lines 1887-1899)

\begin{corollary}\label{res:G3:4}

Every $2pr\in D$ with $r\ge13$ admits an MNQ. In the 23-order list after reuse in Section~\ref{part:G3:3}, this proves the following 17 orders:

\[182,286,338,374,418,442,494,578,598,722,782,874,986,1054,1058,1102,1682.\]

\end{corollary}

\begin{proof}

By Dr\'apal and Wanless~\cite[Theorem~1.1]{DW}, as in Section~\ref{aux:G1}, there is an MNQ at each order $n\ge9$ outside $B\cup D$ and $\{11,12,15,40,42,44,56,66,77,88,90,110\}$. An odd prime $r\ge13$ is outside all these exceptions. Apply Theorem~\ref{res:G3:3} with $s=r$, $m=2p\ge6$. For $r<13$ the possible $(p,r)$ give precisely $18,30,50,70,98,154,242$ (including the squares).

\end{proof}

## Lemma res:G3:6 (register) and its proof as printed in the draft (draft lines 1921-1976)

\begin{lemma}\label{res:G3:6}

In the window $[9,1934]$ there are $161$ members of $B$ and $33$ of $D$. The following table counts positives cumulatively; every unresolved count is the size of the complement of those positives, not a nonexistence result.

\begin{center}\begin{adjustbox}{max width=.98\linewidth}\begin{tabular}{lllll}\hline
Inputs included & $B$ positive & $B$ unresolved & $D$ positive & $D$ unresolved \\\hline
Section~\ref{aux:G1}, its set $E$ & 6 & 155 & 3 & 30 \\
Explicit additions Section~\ref{aux:G2} and Section~\ref{sec:B2} & 79 & 82 & 4 & 29 \\
Fixed affine banks and ordinary product closure & 79 & 82 & 9 & 24 \\
Existing pieces recombined at $646$ & 79 & 82 & 10 & 23 \\
Corollary~\ref{res:G3:4} and the new $154$ certificate & 79 & 82 & 28 & 5 \\\hline\end{tabular}\end{adjustbox}\end{center}

\end{lemma}

\begin{proof}

We group the orders by the first construction that applies, so the following increments are disjoint.

(1) In $B$, Section~\ref{aux:G1} gives $1478,1502,1726,1766,1814,1822$. In $D$ it gives $1702,1798,1886$. Above the window all members are positive by Section~\ref{aux:G1} (for $D$ already above $1922$).
(2) The contribution to $B$ is the set of seventy-three orders in Section~\ref{aux:G2}, including the `cross` entry with host recipe $(6,23)$ and width $9$, giving $9(6\cdot23-1)+1=1234$. The parent certificate has $44$ affine, $14$ outer-MNQ and $15$ midpoint positives, pairwise disjoint. In $D$ add $18$ by Section~\ref{sec:B2} only.
(3) For each listed pair $(m,q)$ in the preceding `transfers` bank, the loop in Section~\ref{aux:G2} verifies the injection, determinant tests and availability of a vertical MNQ with admissible slopes for each full column \emph{before} filtering by target order. Thus Section~\ref{aux:G2} supplies the construction with any MNQ tail $1\le t\le q$. In particular $m=19$ and the following $(q,t)$ work:

\begin{center}\begin{adjustbox}{max width=.98\linewidth}\begin{tabular}{lll}\hline
$19q+t$ & $q$ & $t$ \\\hline
1178 & 61 & 19 \\
1334 & 67 & 61 \\
1406 & 73 & 19 \\
1426 & 73 & 39 \\
1922 & 97 & 79 \\\hline\end{tabular}\end{adjustbox}\end{center}

Each tail $t$ satisfies $9\le t\le q$ and lies outside both even families and the finite exceptional list of Dr\'apal and Wanless~\cite[Theorem~1.1]{DW}. We thus obtain the five orders in the table without searching for new abscissas. The product rule of~\cite[Corollary~2.4]{DW}, used in Section~\ref{aux:G1}, gives an MNQ of order $ab$ from one of order $a$ whenever $a\ge b\ge3$. Applied to the orders known at this stage, it adds no member of either family. In testing $2pr$ one must consider both $a=2p$ and $a=2r$. The factorization $a=pr$, $b=2$ is ineligible.
(4) Lemma~\ref{res:G3:5} adds $646$ from old data. The $23$ remaining at this stage are

\[30,50,70,98,154,182,242,286,338,374,418,442,494,578,598,722,782,874,986,1054,1058,1102,1682.\]

(5) Corollary~\ref{res:G3:4} covers 17 of these, and Lemma~\ref{res:G3:5} covers $154$. Thus among $D$ this leaves exactly

\[\mathord{30,50,70,98,242}.\]

The program `G3/register.py` is a direct calculation of the arithmetic of the register. The explicit `additional` set is the Section~\ref{aux:G2} input, not an inference from the count of 73. The closure is for the specified finite affine banks and ordinary product rule, not all potential affine designs. Omitting larger $q$ in the Section~\ref{aux:G1} bank cannot change the window since $19\cdot401>1934$. The first closure step adds precisely the five orders tabulated and $90=18\cdot5$ outside both families, and the next adds nothing.

The resulting $B$ complement, unchanged from Section~\ref{aux:G2}, is

\[\begin{gathered}
10,14,22,26,34,38,46,58,62,74,82,86,\\
94,106,118,122,134,142,146,158,166,178,194,202,\\
206,214,218,226,254,262,274,278,298,302,314,326,\\
334,358,362,382,386,394,398,422,446,454,458,482,\\
502,526,538,542,554,566,586,614,626,662,674,698,\\
718,734,746,758,766,794,842,866,878,914,922,926,\\
958,974,1046,1094,1238,1262,1466,1486,1654,1838.
\end{gathered}\]

This proves the register.

\end{proof}

## Balanced orders in Section B.2 (draft lines 857-879)

The balanced orders in the same interval are the $33$ integers $2pr\le1934$
with $p,r$ odd primes and $p\le r<2p$, including $p=r$.
Section~\ref{aux:G1} covers $1702,1798,1886$. Removing these and $18$
leaves $29$ orders. For five of them Section~\ref{aux:G3} uses the same
$m=19$ affine data in Lemma~\ref{th:14}. The parameters and resulting
orders correspond as follows:
\[
\begin{array}{c|rrrrr}
 (q,t)&(61,19)&(67,61)&(73,19)&(73,39)&(97,79)\\
 19q+t&1178&1334&1406&1426&1922.
\end{array}
\]
In each case $1\le t\le q$, and the tail exists by
Dr\'apal and Wanless~\cite[Theorem~1.1]{DW}. The shared-point join at
$646=43\cdot15+1$ in Section~\ref{aux:G3} leaves $23$ orders. Among
these the $17$ with $r\ge13$ are
\[182,286,338,374,418,442,494,578,598,722,782,874,986,1054,1058,1102,1682.\]
Every odd prime $r\ge13$ admits an MNQ by
\cite[Theorem~1.1]{DW}. Thus Theorem~\ref{res:G3:3} of
Section~\ref{aux:G3} applies with $s=r$ and $m=2p\ge6$.
Section~\ref{aux:G3} also gives a separate construction at
$154=9\cdot17+1$. This accounts for $3+1+5+1+17+1=28$ balanced orders,
leaving $30,50,70,98,242$ (Section~\ref{aux:G3}).

# Records and search notes for G4/thirty_two_orders.py

Supports Lemmas res:G4:2 and res:G4:3 (Section 6.2) and the hosts of Section 4.5. Moved from draft Section G.4.

LaTeX notation is kept as in the paper source.

## Introduction to Section G.4 with the 50 remaining orders (draft lines 1982-2001)

We start with the $82$ orders of the form $2p$ left by
Section~\ref{aux:G2}. At each of the following $32$ orders we construct
an idempotent Latin operation satisfying $(x*y)*z=x*(y*z)$ exactly when
$x=y=z$, where we test all ordered triples:

\[\begin{gathered}
202,214,226,274,298,334,358,362,382,454,502,526,\\
538,566,586,626,698,718,746,766,866,922,926,958,\\
1046,1094,1238,1262,1466,1486,1654,1838.
\end{gathered}\]

The other $50$ orders are the starting set for Section~\ref{aux:G6}.
The construction here gives no nonexistence result for any of them:

\[\begin{gathered}
10,14,22,26,34,38,46,58,62,74,82,86,\\
94,106,118,122,134,142,146,158,166,178,194,206,\\
218,254,262,278,302,314,326,386,394,398,422,446,\\
458,482,542,554,614,662,674,734,758,794,842,878,914,974.
\end{gathered}\]

## Puncture formulas and the search they motivate (draft lines 2026-2031)

The point of this lemma is to control the puncture at $\infty=(0,0)$, not just the order of the host. For $i\ne0$, with $ij=0$, the maps $L(u)=\infty*u$, $R(u)=u*\infty$ and $u*T(u)=\infty$ on the punctured host satisfy

\[L(i,v)=(P(0,i),v+e_{0i}),\quad R(i,v)=(P(i,0),v+e_{i0}),\quad
T(i,v)=(j,-v-e_{ij}).\]

Indeed, $j\ne0,i$ by idempotence and Latin cancellation. Thus only the row, column and symbol positions of $0$ in $P$ and their offsets affect these maps outside block $0$. For example, for several odd $k$ one can take $P(0,i)$ to cycle through the nonzero labels in order, make $P(i,0)$ step by $+2$ or $-2$ according to parity on that cycle, and put the zero symbols on a reflection there. With zero offsets on those cells, these choices give few distinct differences for $L,R$ and few sums for $T$ in the consecutive numbering $bi+v$. This motivates the search: complete the label Latin table and choose remaining offsets to meet Lemma~\ref{res:G4:1}, then vary an affine coordinate on the outer blocks and an arbitrary prefix on the punctured block $0$. The certificates do not depend on any general assertion of completability.

## Proof of Lemma res:G4:2 as printed in the draft (draft lines 2046-2072)

\begin{proof}

The host in each `stars` record is Lemma~\ref{res:G4:1} applied to the indicated seed, label table and offsets. The finite verifier `G4/thirty_two_orders.py` checks the whole seed, all label Latin and diagonal conditions and the offset hypothesis on all nonconstant projected associative triples. The coordinates are specified by records $(a,c,p_0,\ldots,p_{b-2})$: for zero-based index $\ell$ the image of $\ell+1$ is $p_\ell$ for $\ell<b-1$ and $a\ell+c\pmod q$ thereafter. For each record with $m$ copies the verifier checks $m\in\{3,5\}$, $q=kb-1>4$, order $mq+1$, the bijections, and pairwise disjointness over the copies of

\[D_L(A_i)\cup D_R(A_i)\cup\begin{cases}S(A_i)&m=3,\\\varnothing&m=5.\end{cases}\]

These are precisely Section~\ref{aux:G2}'s hypotheses, including when $q$ is composite. In particular, the construction uses midpoint labels, not an assumed order-three or order-five MNQ.

For the other three orders use Section~\ref{aux:G2}. The order, label count and host size are

\[(362,19,20),\qquad(698,41,18),\qquad(766,45,18).\]

The same three coordinates $A,B,C$ work on every ordered pair of distinct labels for a given host, with offset zero. The order-19 label operation is $i+f(j-i)$ modulo $19$ with

\[f=(0,2,4,7,18,15,9,12,17,16,8,5,1,6,13,11,3,14,10).\]

This avoids imposing the label conditions on a quadratic order-19 operation. The order-41 table is quadratic with slopes $3,11$ and the order-45 table is Lemma~\ref{res:G4:1} with five midpoint blocks of size nine and offsets $e_{ij}=i$. For each label operation $\circ$ the verifier checks both the full MNQ condition and, on every ordered $i\ne j$,

\[i\circ(i\circ j)\ne j,\quad (j\circ i)\circ i\ne j,\quad j\circ(i\circ j)\ne i.\]

For the punctured host it checks bijectivity and

\[D_L(A)\cap D_L(C)=D_R(B)\cap D_R(C)=D_R(A)\cap D_L(B)=\varnothing.\]

Section~\ref{aux:G2} therefore gives the three stated orders. In particular, this accounts for intermediate or final products equal to the identified point, not just triples having it among the inputs.

\end{proof}

## Proof of Lemma res:G4:3 as printed in the draft (draft lines 2083-2105)

\begin{proof}

The parameters $(n,m,q,t)$, with $n=mq+t$, are

\[(1094,17,61,57),\quad (1238,17,71,31),\quad
(1262,17,73,21),\quad (1838,17,103,87).\]

All four values of $q$ are odd primes and satisfy $1\le t\le q$.
Every tail has odd order at least nine outside $\{11,15,77\}$, so each
admits an MNQ by Dr\'apal and Wanless~\cite[Theorem~1.1]{DW}, as in
Section~\ref{aux:G1}. The label tables are the order-17 seed and a conjugate of the order-18 seed (the latter from Section~\ref{sec:B2}). The conjugation was chosen in the smaller fields to make the two tables agree on many common inputs, thereby reducing the number of mixed words to exclude.

The same program carries out the precise finite checks for Section~\ref{aux:G2}. A permutation $p$ in `affine` means $R(i,j)=p^{-1}(H_{18}(p(i),p(j)))$. `outputs` returns the union of the possible values in the two tables, omitting the smaller table outside its domain. For each input triple it takes the Cartesian product of the two intermediate sets and then the intersection of the two final sets. This enumerates exactly the words $(x,y,z,a,b,w)$ satisfying the four product rows $(x,y,a),(y,z,b),(a,z,w),(x,b,w)$ independently in the two tables. Write capitals for the abscissae. For each nonconstant word with no constant row the test is

\[(W-A)(B-X)(Z-Y)\ne(W-X)(B-Y)(Z-A).\]

Otherwise the verifier requires a unique constant row of full label $d<17$. The three \emph{positions} of that row in their given order select the other three rows by incidence. For the abscissae $U,V,H$ of their successive cyclic intersections and $D=s(d)$, the verifier checks pairwise distinctness and bans the slope

\[\frac{(D-H)(V-U)}{(D-U)(V-H)}\]

in column $d$ only. It supplies each column with a fully checked field MNQ of the form $u+c(v-u)$, taking $c$ from a pair avoiding the banned set, with the first slope used for nonzero square differences and the second otherwise. The quick filters in the slope loop only skip candidates: every pair actually used passes the full Latin, diagonal and ordered-triple test. Thus all the tests and inputs of Section~\ref{aux:G2} hold, proving the claim.

\end{proof}

## Fixed data and verification (draft lines 2108-2110)

\subsubsection{Fixed data and verification}\label{part:G4:4}\leavevmode

We encode each matrix by one base-$36$ digit per entry, with spaces separating rows. Coordinates are lists of integers. For the displayed seed tables we test all ordered triples, including $x=z\ne y$. For the larger hosts we verify the conditions of Lemma~\ref{res:G4:1} on every ordered label triple. We then apply the sufficient conditions of Section~\ref{aux:G2} to the final orders. The three disjoint sets of positive orders have sizes $25,3,4$, giving $32$ orders in all and leaving $50$ unresolved. The two sorted lists above give the corresponding orders.

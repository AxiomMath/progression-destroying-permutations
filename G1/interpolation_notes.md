# Notes on the interpolation certificate

Supports Lemmas res:G1:3 and Theorem res:G1:4 (Section 4.2 of the paper). Moved from draft Section G.1.

LaTeX notation is kept as in the paper source.

## Context: how Drápal and Wanless prove Theorems 4.3 and 4.6 (draft lines 1482-1496)

For large fields Dr\'apal and Wanless prescribe five or nine strict signs,
respectively, in the proofs of \cite[Theorems~4.3 and~4.6]{DW}.
Every nonempty subproduct of the corresponding polynomials is geometrically
nonsquare by \cite[Lemmas~4.2 and~4.5]{DW}, so the simultaneous sign
estimate of \cite[Theorem~1.4]{DW} applies. Each character sum in the
expansion comes from a count on a curve,
\[
  \#\{(x,y)\in\mathbb F_q^2:y^2=h(x)\}=q+\sum_{x\in\mathbb F_q}\chi(h(x)),
  \qquad \chi(0)=0.
\]
For strict signs one excludes the roots. Dr\'apal and Wanless check the
fields below the analytic ranges separately. For orders that are not prime
powers, we use the two slopes of the field operation to reduce the
interpolation conditions to two forbidden cross-ratios. With an arbitrary
MNQ we might have to exclude every slope other than $0$ and $1$.

## Eventual existence without search (draft lines 1557-1557)

In particular, \emph{eventual existence does not require any computer search for abscissae}. With just $m=19$, even the crude bounds $|\mathcal D|\le20^6$, $|\mathcal H|\le20^4$ would suffice for eventual existence. The next lemma makes the result effective at small orders.

## Full account of the proof of the effective ranges (Lemma res:G1:3) (draft lines 1577-1587)

The exact finite verification is given in `G1/interpolation.py`. For the displayed $m$, take the tables there at $m,m+1$ (the cycles use the constructions in \cite[\S{}5]{DW}, checked independently). The counts $(|\mathcal D|,|\mathcal H|,\text{bound in \eqref{eq:G1:7} for }|C|=2)$ are respectively

\[(2390,165,1043),\ (4308,200,1503),\ (4622,181,1538),\ (6235,260,1800).\]

For $m=19$ and primes $q>1503$ use \cite{DW} as specified above, then Lemma~\ref{res:G1:2}. For the other pairs the certificate constructs two field slopes and checks \eqref{eq:G1:3}--\eqref{eq:G1:4} exactly. The case $q=121$ uses $F=\mathbb F_{11}[I]/(I^2+1)$, a field since $-1$ is nonsquare modulo 11, encoding $b+Ia$ by $11a+b$ with both digits in $[0,10]$.

For clarity, the prime-field check for slopes $a,b\notin\{0,1\}$ uses $ab,(a-1)(b-1)$ nonzero squares: the two multipliers then carry the two nonzero square classes to different classes, for both $\psi$ and $\psi-\mathrm{id}$. These are permutations, giving Latin rows and columns respectively. The operation is idempotent and commutes with simultaneous translation and multiplication by any nonzero square. An associative triple with $x=y$ has $x*z=x*(x*z)$, whence $z=x*z$ and $x=z$ by cancellation. Otherwise normalize $x=0$ and $y$ to 1 or a fixed nonsquare. The exact check for each such $y$ and all $z$ is

\[\psi(y)+\psi(z-\psi(y))\ne \psi(y+\psi(z-y)).\]

For $121$ we check every ordered triple directly. Each chosen abscissa is tested against every condition for which its index is the largest label, so a successful sequence certifies all conditions. The starting integers merely compress witnesses; there is no probabilistic inference.

## The finite range and the remainder lists (draft lines 1601-1616)

For the finite range let $K$ consist of 1 and the integers guaranteed by \cite[Theorem 1.1]{DW} as specified at the start. Define

\[E=\{mq+t:(m,q)\text{ in Lemma~\ref{res:G1:3}},\ q\le401,\ t\in K,\ 1\le t\le q\}.\]

The remaining cases in family one are precisely the \emph{155} numbers $2p$ with $5\le p\le967$ prime and $2p\notin E$ (largest 1934). In family two the remaining \emph{30} numbers are

\[\begin{gathered}
18,30,50,70,98,154,182,242,286,338,374,418,442,494,578,598,\\
646,722,782,874,986,1054,1058,1102,1178,1334,1406,1426,1682,1922.
\end{gathered}\]

The last loop of `G1/interpolation.py` checks these counts and maxima by exact integer enumeration, including equal primes. Thus no order outside the stated remainder in the two families requires a conjecture.

\end{proof}

The $155+30=185$ orders lie outside the coverage of this interpolation argument alone. For example, interpolation leaves $10$, $14$ and $18$ untreated, but Section~\ref{sec:B2} gives a direct certificate for $18$. Combining the constructions in Theorem~\ref{th:15} gives every order in the second family and all orders in the first family except possibly $10,14,26,34,38$. The separate finite list in \cite[Theorem 1.1]{DW} is not part of the count of $185$.

## Finite checks for the interpolation argument (draft lines 1618-1620)

\subsubsection*{Finite checks for the interpolation argument}\leavevmode

The program `G1/interpolation.py` first checks all small label tables. `patterns` loops through all possible first three labels, both choices for each intermediate product, and the intersection of allowed final outputs. Its `outside` list follows the ordered input/input/output convention in~\eqref{eq:G1:4}. For prime fields `check` chooses distinct abscissae one by one; a failed prefix causes a restart, not an inferred nonexistence. The finite checks require no external libraries.

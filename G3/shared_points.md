# Details of G3/shared_points.py

Supports Lemma res:G3:5 (Section 6.2). Moved from draft Section G.3.2.

LaTeX notation is kept as in the paper source.

## Proof of Lemma res:G3:5 as printed in the draft (draft lines 1910-1916)

\begin{proof}

Apply Section~\ref{aux:G2} with host $Q$ of order $q+1$ pointed at $0$ and outer operation $P$ of order $m$. Use a single triple $A,B,C$ of bijections from $\{1,\dots,q\}$ to $\mathbb Z/q$ on all ordered pairs of different labels, with additive constant zero. The first host is exactly Section~\ref{sec:B2}. The second uses the host and vectors of `cross[16]` in Section~\ref{aux:G2}, now paired with `skeletons[43]` from a different recipe. For $154$ the vectors are new. The complete certificate `G3/shared_points.py` gives the tables and vectors and checks the hypotheses: both tables are MNQs, all three extra outer inequalities hold off the diagonal, and the three intersections of displacement sets in Section~\ref{aux:G2} are empty. Here `disp(vec,1)` uses $u\mapsto Q(0,u)$ and `disp(vec,0)` uses $u\mapsto Q(u,0)$. The final `check` in each iteration also independently verifies the whole glued table, using index $0$ for the shared point and $1+iq+u$ for the point $u+1$ in copy $i$.

For example, at $154$ the two left displacement sets for $A,C$ are $\{3,7,9,10,14,15,16\}$ and $\{1,2,4,5,6,11,12,13\}$; the two right sets for $B,C$ are $\{2,4,5,7,12,13,14\}$ and $\{1,6,8,9,10,11,15\}$; the right set for $A$ and left set for $B$ are $\{2,3,5,8,9,10,11,13,14\}$ and $\{4,6,7,12,15,16\}$. Thus the construction uses no assumption about order $14$ or $22$.

\end{proof}

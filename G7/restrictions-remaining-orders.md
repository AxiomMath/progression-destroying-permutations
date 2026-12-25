# Searches at the orders left after the constructions (moved from draft G.7, "Orders remaining after the search")

Heuristic and bounded searches that found nothing; no result of the paper depends on them.

The three lists contain exactly fourteen orders. We check the full tables independently of the searches for witnesses. The smaller fixed-set tests and the preliminary consistency test are auxiliary.

- At $22$ and $58$ we tested one fixed point and a regular action on the rest by $(a,i)(b,j)=(a+u^i b,i+j)$ with $(\ell,u)=(7,2),(19,7)$, coordinates modulo $\ell,3$. The initial depth-first search of partial rows allowed $30$ million expanded nodes at each order. At $22$ we also varied the two actions of the fixed point, allowing up to $630$ million nodes per choice. Only the explicit first witness in Lemma~\ref{res:G7:1} is used. No exhaustion is asserted at either order.
- For Lemma~\ref{res:G7:2} we used the indicated $(q,t)$ and holes, randomized the two offset vectors with $c_0=0$, and searched for the $D_i$ by successive bipartite matchings between short indices and available differences, filtering edges for mixed-triple conflicts. With the order as the random seed, the successful offset trial numbers (including discarded draws, starting at one) were $6,721,437,4,1$ respectively. The heuristic filters need not be sufficient or necessary: the expanded tables, not the search filters, are the certificates.
- For the nine targets through $62$ we also considered two cyclic layers of length $n/2$ as in Section~\ref{sec:B2}, starting with diagonals and the normalization in Lemma~\ref{res:G7:3}. At $22,26,34,38,46,58,62$ these were limited to $10$ million expanded nodes per order. Further heuristic partial-table repairs with the order as seed ran $300{,}000$ steps each at those seven orders, plus $700{,}000$ steps for the fixed-point action at $58$. The exhaustive conclusions are those of Lemma~\ref{res:G7:3}.

Of these eight orders, $46,58,62$ admit the constructions in Section~\ref{aux:G9}. At $10$ and $14$ the exclusion of all nontrivial automorphisms leaves open the possibility of asymmetric examples.

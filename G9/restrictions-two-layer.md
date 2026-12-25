# Two-layer exhaustion at 26, 34, 38 (supports Lemma res:G9:4)

Moved from the proof of Lemma res:G9:4 in the draft (G.9).

These equalities are exactly the remaining Latin constraints since every row and column is a translate of a representative. They give a graph on $2p$ bits; the edges for either fixed $j$ are a perfect matching, so there are at most $p$ components. `join` recolors one entire component to merge each such pair, keeping the distinguished colors $0,p$ and rejecting a merge of the two. Remaining color names are representatives, since a merge never changes the representative of the retained color.

The program `G9/two_layer.c` tries both bit choices per component except for the two forced colors. `value` holds representative rows with $-1$ for undefined entries. At each extension `valid` only rejects an already fully evaluated nonconstant associative triple. To see the indexing, take the first point $(i,0)$ by simultaneous translation, the middle point encoded by `mid` as layer times $p$ plus residue, and the last point of layer `diff/prime` and coordinate `mid+diff` modulo $p$. `left` is the first inner product and `right` the second inner product relative to the middle coordinate. Thus the left outer entry is relative to the coordinate of `left`, whereas the right outer entry is absolute. Adding back `left` modulo $p$ gives the comparison in the code. Skipping middle equal to first is valid: $x*z=x*(x*z)$ implies $z=x*z$ by left cancellation, and $x=z$ by right cancellation and idempotence. Nothing skips last equal to first. Testing partial assignments cannot lose a solution, since filled entries remain fixed in every completion. On backtracking all entries belonging to the selected component are cleared. `abort()` at a passing complete assignment would disprove the claim.

The enumeration `G9/two_layer.c` treats every normalized coefficient tuple, with no bound on the number of nodes or conflicts. The columns give the order, the number of normalized coefficient tuples, the number with consistent component constraints, the number of attempted component assignments (including forced ones), and the number of full assignments tested after pruning.

```
26 175692 96381 241726 4980
34 810000 319565 930670 25488
38 1503378 737761 2275024 29544
```

The first count after the order is $(p-2)^4(p-1)$. Indices are below $2p\le38$ for points, below $p\le19$ for residues and component-list positions, and every possible `match` index is filled before use by the slope test. No undefined value is used as an index. The nonnegative corrected residues fit signed `int` (the largest raw slope computation is at most $18^2+18$). Even without pruning there are fewer than $2^{20}$ component nodes per coefficient tuple, so all counts fit signed 64-bit integers. This proves the stated restricted exclusion.

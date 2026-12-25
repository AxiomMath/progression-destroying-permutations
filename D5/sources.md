# D5: the source files of Elkies-Swaminathan and how the search reads

Used in Section 7.6 of the paper (labels aux:D5, res:D5:1, res:D5:2).

## Identification

The source archive is arXiv:1601.07541v3 (downloaded by `D5/run.sh`). The two members are identified by their own digests, so the compression of the archive does not matter. Byte counts and digests are of the original bytes, before any line-ending conversion.

| Object | Bytes | SHA-256 |
|---|---|---|
| Source archive | 225326 | 7d90481915941cab8a74817c4c585d7de070791a798378f6b07b9caad7673075 |
| Database.txt | 519390 | 040bfff8872db691fbc2978dad77b065064cc86d760a2346e562bae4b14103da |
| CheckCode.txt | 5697 | 6daeded1c6943aaae18481e4a1426cc833065323b3eb77feda3aff3cd4d47dc5 |

`D5/audit.py` asserts the two member digests.

## Line references (one-based, blank lines included)

- The passage of the article describing the tables is lines 720-743 of `noap-revised.tex`.
- `Database.txt` line 1 is the header. By that header, the list at the end of a `True` row is indexed by the inputs 0,1,...,p-1. It is not the inverse table, and y,z are the input partners in the swaps, not their reciprocals.
- Lines 3-211 are the 209 prime rows, p = 11, ..., 1303. The flag is `False` exactly on lines 3, 4, 8, 9 (p = 11, 13, 29, 31).
- Lines 215-218 are the extension-field rows 5^2, 5^3, 7^2, 7^3. They are selected by a separate rule that starts at line 81 of `CheckCode.txt` and uses the actual second-swap indices on lines 134-137.

## Reading of CheckCode.txt (prime-field part)

Notation: i = y, k = z, and the source's function `h` is written H (the permutation f_{y,z}) to keep it apart from the field element h = 1/3.

- Lines 8-21: one-based prime indices 5 <= j <= 213, the seed f, and the integer list B = [0, h, 2h, 1, 3 inv_p(2), 3], where inv_p is the least nonnegative inverse. In the membership tests the products 2h and 3 inv_p(2) are *not* reduced modulo p.
- Lines 23-43: run through i = 0,...,p-1 outside B. The piecewise values at 3, i are i^{-1}, h and the other values are unchanged; the product in the last condition vanishes exactly at the two edited inputs. Lines 33-38 reject on the first zero among the four tests that make up I(f_y; 3, i). The loop stops at the first pass. If nothing passes, line 45 prints the flag and the prime. Since p >= 11 > |B| there is always a candidate.
- Lines 46-62: keep this first i and try k = 0,...,p-1 outside B with i appended. Because p >= 11 gives h != 3, and the exclusions make 3, i, h, k distinct and different from 0, 1, the piecewise assignments H(h) = k^{-1}, H(k) = 3 really swap G(h), G(k).
- Lines 63-68: apply the two residues 2U(t+s)-U(t)-U(t+2s) and 2U(t)-U(t-s)-U(t+s) first at t = 3, then at t = k (this is I(H; 3, k), where it should be I(H; h, k)).
- Lines 69-74: stop at the first pass, with no backtracking to another i. Line 73 prints the flag, the prime and the two parameters, not a list of images.

## What audit.py checks

- Prime list: trial division for 2 <= n < 1307 (213 primes); indices 5-213 are compared in order with lines 3-211. Every line must match one of two full-line grammars for the expected prime, with no skipping on a parse failure. For each `True` line the list has length p, sorts to 0..p-1, and equals the result of the two simultaneous pairwise swaps.
- Selection: the predicates are evaluated directly from the piecewise formulas, including every earlier rejected candidate, with negative arguments reduced modulo p. A first-stage failure gives no parameter, and exhausting the second stage would give only a first parameter. That second case never happens.
- Census (`endpoints`): all 0 <= a < c < p, with b = (a+c)(p+1)/2 mod p, testing U(a)+U(c)-2U(b) mod p. That is 54,831,621 pairs; it gives 309 classes (618 ordered survivors). Each hit is rechecked for distinct entries and equal steps on both inputs and images.
- Second census (`through`): from each edited site and every other entry, take both (left endpoint, midpoint) orders and complete with c = 2b-a. This confirms that f_y has no survivor through 3, y and that the result agrees with the global census. A rowwise check shows that the class of (h,2h,1) avoids 3 and y.
- Repair: repeat the second search with h in place of 3 (`fixed_z` column of `D5/register.txt`).

Expected standard error of `audit.py` (also in README):

```
false [11, 13, 29, 31] pairs 54831621 hist [(0, 44), (1, 60), (2, 54), (3, 47)]
no_repair [17] changed 160
```

Register columns (`D5/register.txt`): `line` refers to Database.txt; `valid`/`invalid` apply to `True` rows only; `classes` counts survivors up to reversal; `input` is the first hit in lexicographic endpoint-pair order (a,c), written in AP order (a,b,c), followed by the three images in the same order; `fixed_z` is the corrected choice of Lemma res:D5:4; a dash means no entry, including exhaustion of the corrected search at 17.

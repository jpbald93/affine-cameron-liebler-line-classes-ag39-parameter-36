## Numbered Statements and Named Tables

* **Problem 1.1.**
  * **Statement:** Does the three-dimensional affine space $\text{AG}(3,9)$ over $\text{GF}(9)$ possess a Cameron–Liebler line class with parameter $x = 36$?

* **Definition 2.1.**
  * **Statement:** For an integer parameter $x$, a *class* in $\text{AG}(3,9)$ is a pair $(L, k)$ consisting of a subset $L$ of the 7371 affine lines and an integer-valued function $k : \text{points} \to \mathbb{Z}$ on the 729 points of $\text{AG}(3,9)$ such that:
    1. (Condition S1) For every affine line $\ell$, the sum of $k_P$ over the 9 points $P$ incident with $\ell$ equals $9 y_\ell$, where $y_\ell = 1$ if $\ell \in L$ and $y_\ell = 0$ if $\ell \notin L$.
    2. (Condition S2) The sum of $k_P$ over all 729 points $P$ of $\text{AG}(3,9)$ equals $9x$.

* **Lemma 2.2** (the index is determined).
  * **Statement:** For any two classes $(L, k)$ and $(L, k')$ in $\text{AG}(3,9)$ that share the same line set $L$, the functions $k$ and $k'$ are identical ($k_P = k'_P$ for all points $P$).

* **Lemma 2.3** (degrees and size).
  * **Statement:** Let $(L, k)$ be a class in $\text{AG}(3,9)$ of parameter $x$. Then for every point $P$, the degree $u_P$ (the number of lines in $L$ incident with $P$) is given by $u_P = x + 10k_P$, and the total number of lines in $L$ is $|L| = 91x$.

* **Lemma 2.4** (second moment).
  * **Statement:** For any class $(L, k)$ in $\text{AG}(3,9)$ of parameter $x$, the sum of the squares of the values $k_P$ over all 729 points $P$ of $\text{AG}(3,9)$ satisfies $\sum_P k_P^2 = \frac{9x(91-x)}{10}$.

* **Lemma 2.5** (plane type).
  * **Statement:** Let $(L, k)$ be a class in $\text{AG}(3,9)$. For every affine plane $\sigma$, the sum of $k_P$ over the 81 points $P \in \sigma$ is equal to $9j_\sigma$, where $j_\sigma$ is the number of lines of $L$ contained in $\sigma$ in each of the 10 directions of $\sigma$ (this number is independent of the chosen direction in $\sigma$). Furthermore, $0 \le j_\sigma \le 9$, and the total number of lines of $L$ contained in $\sigma$ is $10j_\sigma$.

* **Lemma 2.6** (flag identity).
  * **Statement:** Let $(L, k)$ be a class in $\text{AG}(3,9)$. For every affine plane $\sigma$ and every point $P \in \sigma$, the number of lines in $L$ that lie in $\sigma$ and pass through $P$ is equal to $k_P + j_\sigma$. Consequently, $0 \le k_P + j_\sigma \le 10$.

* **Lemma 2.7** (plane second moment).
  * **Statement:** Let $(L, k)$ be a class in $\text{AG}(3,9)$. For every affine plane $\sigma$, the sum of $k_P^2$ over all 81 points $P \in \sigma$ is $\sum_{P \in \sigma} k_P^2 = 9j_\sigma(10 - j_\sigma)$.

* **Lemma 2.8** (profiles).
  * **Statement:** Let $(L, k)$ be a class in $\text{AG}(3,9)$ of parameter $x$. For any parallel class of 9 affine planes, if $j_1, \dots, j_9$ denote their respective plane types, then $\sum_{i=1}^9 j_i = x$ and $\sum_{i=1}^9 j_i^2 = \frac{x(x+9)}{10}$.

* **Lemma 2.9** (directions).
  * **Statement:** Let $(L, k)$ be a class in $\text{AG}(3,9)$ of parameter $x$. Every one of the 91 directions (parallel classes of lines) contains exactly $x$ lines from $L$. Equivalently, in the projective completion $\text{PG}(3,9)$ of $\text{AG}(3,9)$, every point on the plane at infinity $H_\infty$ is incident with exactly $x$ lines of the projective completion of $L$.

* **Lemma 2.10** (complement).
  * **Statement:** If $(L, k)$ is a class in $\text{AG}(3,9)$ of parameter $x$, then the pair consisting of the complementary set of affine lines (all affine lines not in $L$) and the function $1 - k$ (assigning $1 - k_P$ to each point $P$) forms a class in $\text{AG}(3,9)$ of parameter $81 - x$.

* **Lemma 2.11** (projective completion).
  * **Statement:** Let $(L, k)$ be a class in $\text{AG}(3,9)$ of parameter $x$. In the projective completion $\text{PG}(3,9) = \text{AG}(3,9) \cup H_\infty$, assign to each affine point $P$ the weight $k_P/9$ and to each point of the plane at infinity $H_\infty$ the weight $0$. Under this assignment, the sum of weights of the points on any projective line $\ell$ is $0$ or $1$, which equals its indicator for belonging to $L$ (namely, $1$ if $\ell \in L$ and $0$ otherwise); in particular, $L$ is a Cameron–Liebler line class of $\text{PG}(3,9)$ with parameter $x$ in the weight form of [AG39B, Lemma 2.1]. Conversely, any Cameron–Liebler line class of $\text{PG}(3,9)$ with parameter $x$ that contains none of the lines of $H_\infty$ is a class of $\text{AG}(3,9)$ with parameter $x$.

* **Theorem 3.1** (the spectrum).
  * **Statement:** If $L$ is a class of $\text{AG}(3,9)$ with parameter $x$, then $x$ must belong to the eight-element set $\{0, 1, 36, 40, 41, 45, 80, 81\}$.

* **Table 1.**
  * **Statement:** A table listing the eight admissible parameters from Theorem 3.1 and their realization status as classes in $\text{AG}(3,9)$:
    * Parameter $0$: realised by the empty class of lines.
    * Parameter $1$: realised by the set of $91$ lines passing through a single point.
    * Parameter $36$: open (this is Problem 1.1).
    * Parameters $40, 41$: realised ($40$ is realised by a known class, and $41$ is realised by its complement via Lemma 2.10).
    * Parameter $45$: open; it is the parameter of the complement of a class with parameter $36$ (via Lemma 2.10).
    * Parameter $80$: realised as the complement of the class with parameter $1$.
    * Parameter $81$: realised by the set of all $7371$ affine lines.

* **Theorem 3.2.**
  * **Statement:** There exist classes in $\text{AG}(3,9)$ realizing the parameters $x \in \{0, 1, 40, 41, 80, 81\}$.

* **Theorem 4.1.**
  * **Statement:** Let $(L, k)$ be a class in $\text{AG}(3,9)$ with parameter $x = 36$. Then:
    1. For every point $P$, the index $k_P$ is an integer satisfying $-3 \le k_P \le 5$, and the degree $u_P$ of $P$ belongs to $\{6, 16, 26, 36, 46, 56, 66, 76, 86\}$.
    2. For every affine plane $\sigma$, the plane type $j_\sigma$ satisfies $1 \le j_\sigma \le 7$, meaning that every affine plane contains between $10$ and $70$ lines of $L$ (inclusive, in multiples of $10$).
    3. For every parallel class of $9$ planes, the multiset of their $9$ plane types is one of the $12$ multisets listed in Table 2.
    4. Every one of the $91$ directions of lines contains exactly $36$ lines of $L$, and for every parallel class of planes, each of the $10$ line directions parallel to those planes carries altogether $36$ lines of $L$ distributed across its $9$ planes.

* **Lemma 4.2** (the two-value case).
  * **Statement:** Let $(L, k)$ be a class in $\text{AG}(3,9)$ with parameter $36$ such that the function $k$ takes exactly two distinct values across all points. Then those two values are $-1$ and $2$, taken on $378$ points and $351$ points respectively. Furthermore, every affine line intersects the point set $X = \{P : k_P = 2\}$ in either $3$ or $6$ points, and for every affine plane $\sigma$, the plane type $j_\sigma$ is either $3$ or $6$.

* **Table 2.**
  * **Statement:** The list of all $12$ moment-admissible profiles for a parallel class of $9$ planes in a class of parameter $36$, where each profile is a multiset of $9$ integers in $[1,7]$ whose sum is $36$ and whose sum of squares is $162$ (not claimed to be realised by actual classes):
    1. $\{7, 6, 4, 4, 3, 3, 3, 3, 3\}$
    2. $\{7, 5, 5, 4, 4, 3, 3, 3, 2\}$
    3. $\{7, 5, 4, 4, 4, 4, 4, 2, 2\}$
    4. $\{7, 4, 4, 4, 4, 4, 4, 4, 1\}$
    5. $\{6, 6, 6, 3, 3, 3, 3, 3, 3\}$
    6. $\{6, 6, 5, 5, 3, 3, 3, 3, 2\}$
    7. $\{6, 6, 5, 4, 4, 4, 3, 2, 2\}$
    8. $\{6, 6, 4, 4, 4, 4, 4, 3, 1\}$
    9. $\{6, 5, 5, 5, 5, 3, 3, 2, 2\}$
    10. $\{6, 5, 5, 5, 4, 4, 3, 3, 1\}$
    11. $\{5, 5, 5, 5, 5, 5, 2, 2, 2\}$
    12. $\{5, 5, 5, 5, 5, 4, 4, 2, 1\}$

* **Remark 4.3** (the projective reading).
  * **Statement:** For a class $(L, k)$ of parameter $36$ in $\text{AG}(3,9)$, assigning weight $k_P/9$ to each affine point $P$ and weight $0$ to each point of $H_\infty$ makes $L$ a Cameron–Liebler line class of $\text{PG}(3,9)$ with parameter $36$ (by Lemma 2.11). Equivalently (by Lemma 2.9), in $\text{PG}(3,9)$, every point of $H_\infty$ has degree $36$ and every affine point $P$ has degree $36 + 10k_P$. Furthermore, by [AG39B, Lemma 2.3(c)], taking the union $L \cup \text{Line}(H_\infty)$ of $L$ with all $91$ lines contained in $H_\infty$ yields a Cameron–Liebler line class of $\text{PG}(3,9)$ with parameter $37$. The current text does not decide whether a Cameron–Liebler line class of parameter $36$ or $37$ exists in $\text{PG}(3,9)$.

* **Lemma 5.1** ([AG39B, Appendix A]).
  * **Statement:** Every prime-order subgroup of the collineation group $\text{A}\Gamma\text{L}(3,9)$ of $\text{AG}(3,9)$ is conjugate to one of twelve subgroups, generated respectively by the following maps (where $J_3$ denotes the regular unipotent $3\times 3$ matrix, $B \in \text{GL}(2,9)$ is an element of order $5$, and $\omega$ is a Singer element of $\text{GL}(3,9)$):
    1. $v \mapsto -v$, with $365$ point orbits, $3731$ line orbits, and $455$ plane orbits.
    2. $\text{diag}(-1,-1,1)$, with $369$ point orbits, $3731$ line orbits, and $419$ plane orbits.
    3. $\text{diag}(-1,1,1)$, with $405$ point orbits, $3771$ line orbits, and $455$ plane orbits.
    4. $v \mapsto v^3$, with $378$ point orbits, $3744$ line orbits, and $429$ plane orbits. `AMBIGUOUS: Whether v \mapsto v^3 denotes componentwise Frobenius cubing in a chosen basis over GF(3) is not defined in the extract.`
    5. $v \mapsto v + e_1$, with $243$ point orbits, $2511$ line orbits, and $333$ plane orbits.
    6. $v \mapsto v + v_3 e_1$, with $297$ point orbits, $2565$ line orbits, and $333$ plane orbits. `AMBIGUOUS: Whether v_3 in generators 6, 7, and 8 denotes the third coordinate of the vector v or the Frobenius image v^3 is not specified in the text.`
    7. $v \mapsto v + v_3 e_1 + e_2$, with $243$ point orbits, $2511$ line orbits, and $279$ plane orbits.
    8. $v \mapsto v + v_3 e_1 + e_3$, with $243$ point orbits, $2457$ line orbits, and $279$ plane orbits.
    9. $v \mapsto J_3 v$, with $249$ point orbits, $2463$ line orbits, and $279$ plane orbits.
    10. $B \oplus 1$, with $153$ point orbits, $1475$ line orbits, and $171$ plane orbits.
    11. $v \mapsto \omega^{104} v$, with $105$ point orbits, $1053$ line orbits, and $117$ plane orbits.
    12. $v \mapsto \omega^{56} v$, with $57$ point orbits, $567$ line orbits, and $63$ plane orbits.

* **Proposition 5.2** (point reflection).
  * **Statement:** There is no class in $\text{AG}(3,9)$ with parameter $36$ that is invariant under a point reflection $v \mapsto 2c - v$ (for any centre $c \in \text{AG}(3,9)$).

* **Corollary 5.3.**
  * **Statement:** No class in $\text{AG}(3,9)$ with parameter $36$ is invariant under any collineation of order $4$ whose square is either a point reflection or a conjugate of $\text{diag}(-1,-1,1)$ (such as $v \mapsto \omega^{182}v$, whose square is $v \mapsto -v$).

* **Proposition 5.4** (the half-turn).
  * **Statement:** No class in $\text{AG}(3,9)$ with parameter $36$ is invariant under an involution that fixes an affine line $A$ pointwise and acts as $-1$ on a complementary direction plane (which in suitable coordinates is the map $\text{diag}(-1,-1,1)$).

* **Theorem 5.5.**
  * **Statement:** No class in $\text{AG}(3,9)$ with parameter $36$ is invariant under any point reflection or under any conjugate of $\text{diag}(-1,-1,1)$. Consequently, if a class with parameter $36$ has a non-trivial stabiliser in $\text{A}\Gamma\text{L}(3,9)$, that stabiliser must contain a subgroup conjugate to one of the ten prime-order subgroups marked as "not decided" in Table 3.

* **Table 3.**
  * **Statement:** A table specifying the twelve SAT instances in the general-mode encoding for a class of parameter $x = 36$ (incorporating vertical flags and point line sums, quotiented by the orbits of each of the twelve prime-order subgroups from Lemma 5.1), giving for each class its label, generator, group order, number of boolean variables, number of clauses, and resolution state:
    1. Class `neg`: generator $-v$, order $2$, $1,014,543$ variables, $15,917,899$ clauses, state `UNSAT`.
    2. Class `homology`: generator $\text{diag}(-1,-1,1)$, order $2$, $994,159$ variables, $15,825,307$ clauses, state `UNSAT`.
    3. Class `line2`: generator $\text{diag}(-1,1,1)$, order $2$, $1,014,127$ variables, $16,039,371$ clauses, state `not decided`.
    4. Class `baer`: generator $v \mapsto v^3$, order $2$, $1,000,310$ variables, $15,892,929$ clauses, state `not decided`.
    5. Class `trans`: generator $v \mapsto v+e_1$, order $3$, $698,075$ variables, $10,782,675$ clauses, state `not decided`.
    6. Class `tv`: generator $v \mapsto v+v_3e_1$, order $3$, $844,577$ variables, $12,123,171$ clauses, state `not decided`.
    7. Class `tvb2`: generator $v \mapsto v+v_3e_1+e_2$, order $3$, $815,795$ variables, $11,824,821$ clauses, state `not decided`.
    8. Class `tvb3`: generator $v \mapsto v+v_3e_1+e_3$, order $3$, $805,265$ variables, $11,620,107$ clauses, state `not decided`.
    9. Class `j3`: generator $J_3v$, order $3$, $796,553$ variables, $11,569,131$ clauses, state `not decided`.
    10. Class `ord5`: generator $B \oplus 1$, order $5$, $394,319$ variables, $6,262,459$ clauses, state `not decided`.
    11. Class `ord7`: generator $\omega^{104}v$, order $7$, $417,923$ variables, $5,567,523$ clauses, state `not decided`.
    12. Class `ord13`: generator $\omega^{56}v$, order $13$, $305,117$ variables, $3,638,523$ clauses, state `not decided`.

---

## Undefined Terms and Notations Used in the Text

* **General Geometric and Algebraic Terms:**
  * $\text{GF}(9)$, $\text{AG}(3,9)$, $\text{PG}(3,q)$, $\text{PG}(3,9)$ (basic definitions of the finite field and affine/projective spaces are assumed, though point/line/plane/direction counts for $\text{AG}(3,9)$ are stated).
  * *Parallel class of planes* (used in §1, Lemma 2.8, Theorem 4.1, §6 without explicit definition, unlike *direction*, which is defined as a parallel class of lines in §2).
  * *Projective completion* and *plane at infinity* $H_\infty$ (and *line at infinity*, $\text{Line}(H_\infty)$).
  * *Complement* of a line set $L$.
  * $\text{GL}(2,9)$, $\text{GL}(3,9)$, and the collineation group $\text{A}\Gamma\text{L}(3,9)$.
  * *Stabiliser* and *invariance* of a class $(L, k)$ under a group element.
  * *Orbits* and *orbit quotient* on points, lines, and planes.
  * *Complementary direction plane* (in Proposition 5.4).

* **Class and Combinatorial Design Terminology:**
  * *Index* (used to refer to the function $k$ or value $k_P$, inferred from context in §1 and Lemma 2.2, never formally introduced in Definition 2.1).
  * *Set of type $(3,6)$* and *heavy lines* (in §1: a set of 351 points meeting every line in 3 or 6 points is mentioned, with its "heavy lines" forming a class, without explicitly stating that "heavy lines" means the 6-secants).
  * *Two-weight case* (used in §4, §5, §6 to refer to what Lemma 4.2 calls the *two-value case*, where $k$ takes only two values).
  * *Cameron–Liebler line class of $\text{PG}(3,q)$* and its *weight form* (referenced from external citations [DMSS20] and [AG39B, Lemma 2.1]).
  * *Line spreads* (mentioned in passing in §1 in reference to [DMSS20]).
  * *The known class of parameter 40* and *earlier cyclic searches* (in §2, Table 1, Theorem 3.2).
  * *Ternary line code* and its *dual* (in §6).

* **Group Generators and Matrix Notations in §5:**
  * Standard basis vectors $e_1, e_2, e_3$ and coordinates of $v$ (specifically $v_3$ in $v \mapsto v + v_3 e_1$, etc.).
  * $v \mapsto v^3$ (how cubing acts on a vector in $\text{AG}(3,9)$).
  * *Regular unipotent matrix* $J_3$.
  * The specific matrix $B \in \text{GL}(2,9)$ of order 5 and the block-diagonal notation $B \oplus 1$.
  * *Singer element* $\omega$ of $\text{GL}(3,9)$ (and how $\omega^{104}, \omega^{56}, \omega^{182}$ act on vectors $v$).
  * *Homology* and *baer* (used as labels/descriptions for $\text{diag}(-1,1,1)$, $\text{diag}(-1,-1,1)$, and $v \mapsto v^3$).

* **Computational and Encoding Terms:**
  * *C5* (in §1: "re-checked in C5").
  * *SAT encoding E1* and *integer model E2* (in §2).
  * *General-mode instances*, *vertical flags*, *point line sums*, *clauses*, *vars*, *UNSAT*, *seeds*, and *hashes* (in §1, §5, Table 3, §6).

I read only the text of this message.
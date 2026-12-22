### Numbered Statements and Named Tables

**Problem 1.1**
This problem asks whether there exists a Cameron–Liebler line class with parameter $x = 36$ in the three-dimensional affine space $AG(3,9)$ over the finite field $GF(9)$.

**Definition 2.1**
Let $x$ be an integer. A *class* of parameter $x$ in $AG(3,9)$ is an ordered pair $(L, k)$, where $L$ is a subset of the 7371 affine lines of $AG(3,9)$ and $k$ is an integer-valued function on the 729 points of $AG(3,9)$ ($k : \text{points} \to \mathbb{Z}$, $P \mapsto k_P$), such that two conditions hold:
1. (S1) For every affine line $\ell$ of $AG(3,9)$, the sum of $k_P$ over the 9 points $P$ incident with $\ell$ equals $9 y_\ell$, where $y_\ell = 1$ if $\ell \in L$ and $y_\ell = 0$ if $\ell \notin L$.
2. (S2) The sum of $k_P$ over all 729 points $P$ of $AG(3,9)$ equals $9x$.

**Lemma 2.2**
For any subset $L$ of affine lines of $AG(3,9)$ and any two integer-valued functions $k$ and $k'$ on the points of $AG(3,9)$, if both $(L, k)$ and $(L, k')$ are classes (in the sense of Definition 2.1), then $k_P = k'_P$ for every point $P$. (`AMBIGUOUS: The statement of Lemma 2.2 does not explicitly state whether (L, k) and (L, k') must have the same parameter x, though by (S2) having the same L and the proof only using (S1) implies their parameters must also agree.`)

**Lemma 2.3**
Let $(L, k)$ be a class of parameter $x$ in $AG(3,9)$. Then for every point $P$ of $AG(3,9)$, the degree of $P$ (the number of lines in $L$ passing through $P$), denoted $u_P$, is equal to $x + 10 k_P$. Furthermore, the total number of lines in $L$ is $|L| = 91x$.

**Lemma 2.4**
Let $(L, k)$ be a class of parameter $x$ in $AG(3,9)$. The sum of the squares of the values $k_P$ over all 729 points $P$ of $AG(3,9)$ satisfies $\sum_P k_P^2 = \frac{9x(91 - x)}{10}$.

**Lemma 2.5**
Let $(L, k)$ be a class in $AG(3,9)$, and let $\sigma$ be any affine plane in $AG(3,9)$. The sum of $k_P$ over the 81 points $P$ in $\sigma$ equals $9 j_\sigma$, where $j_\sigma$ is the number of lines in $L$ contained in $\sigma$ that belong to any single one of the 10 directions of lines in $\sigma$ (this count is independent of which of the 10 directions in $\sigma$ is chosen). In particular, $0 \le j_\sigma \le 9$, and the total number of lines of $L$ contained in $\sigma$ is $10 j_\sigma$.

**Lemma 2.6**
Let $(L, k)$ be a class in $AG(3,9)$, let $\sigma$ be an affine plane, and let $P$ be a point lying in $\sigma$. The number of lines in $L$ that lie in $\sigma$ and pass through $P$ is equal to $k_P + j_\sigma$. Consequently, $0 \le k_P + j_\sigma \le 10$.

**Lemma 2.7**
Let $(L, k)$ be a class in $AG(3,9)$ and let $\sigma$ be an affine plane with plane type $j_\sigma$. The sum of $k_P^2$ over all 81 points $P$ lying in $\sigma$ is equal to $9 j_\sigma (10 - j_\sigma)$.

**Lemma 2.8**
Let $(L, k)$ be a class of parameter $x$ in $AG(3,9)$. For any parallel class of 9 affine planes, if $j_1, j_2, \dots, j_9$ denote their respective plane types, then $\sum_{i=1}^9 j_i = x$ and $\sum_{i=1}^9 j_i^2 = \frac{x(x + 9)}{10}$.

**Lemma 2.9**
Let $(L, k)$ be a class of parameter $x$ in $AG(3,9)$. For every one of the 91 directions $d$ of $AG(3,9)$, there are exactly $x$ lines of $L$ having direction $d$. Equivalently, in the projective completion $PG(3,9)$ of $AG(3,9)$, every point on the plane at infinity $H_\infty$ is incident with exactly $x$ lines of $L$.

**Lemma 2.10**
If $(L, k)$ is a class of parameter $x$ in $AG(3,9)$, then the pair consisting of the complement of $L$ (within the set of all 7371 affine lines) and the function $1 - k$ (assigning $1 - k_P$ to each point $P$) forms a class of parameter $81 - x$.

**Lemma 2.11**
Let $(L, k)$ be a class of parameter $x$ in $AG(3,9)$. In the projective completion $PG(3,9) = AG(3,9) \cup H_\infty$, assign to each affine point $P$ the rational weight $k_P / 9$ and to each point of the plane at infinity $H_\infty$ the weight $0$. Under this assignment, for every projective line $\ell$ of $PG(3,9)$, the sum of the weights of the points on $\ell$ is either $0$ or $1$, and this sum equals the indicator of whether $\ell \in L$ (i.e., $1$ if $\ell \in L$ and $0$ if $\ell \notin L$). In particular, $L$ is a Cameron–Liebler line class of $PG(3,9)$ with parameter $x$ according to the weight formulation of [AG39B, Lemma 2.1].

**Theorem 3.1**
Assuming the list of admissible parameters for projective Cameron–Liebler line classes from [AG39B, §9], if $L$ is a class of $AG(3,9)$ with parameter $x$, then $x$ must belong to the eight-element set $\{0, 1, 36, 40, 41, 45, 80, 81\}$.

**Table 1**
This table lists the eight admissible parameters $x$ from Theorem 3.1 along with whether a class with that parameter is known to exist ("status"):
- Parameter $0$: realised by the empty class (containing $0$ lines).
- Parameter $1$: realised by the set of $91$ lines passing through a single point.
- Parameter $36$: open (this is Problem 1.1).
- Parameters $40, 41$: realised; $40$ is realised by a known class, and $41$ is realised by its complement via Lemma 2.10.
- Parameter $45$: open; it is the complement of a class with parameter $36$ via Lemma 2.10.
- Parameter $80$: realised as the complement of the class with parameter $1$.
- Parameter $81$: realised by the set of all ($7371$) affine lines.

**Theorem 3.2**
In $AG(3,9)$, there exist classes $(L, k)$ realizing each of the parameters $x \in \{0, 1, 40, 41, 80, 81\}$.

**Theorem 4.1**
Let $(L, k)$ be a class in $AG(3,9)$ with parameter $x = 36$. Then the following four structural properties hold:
1. For every point $P \in AG(3,9)$, the index $k_P$ is an integer satisfying $-3 \le k_P \le 5$, and the degree $u_P$ of $P$ belongs to $\{6, 16, 26, 36, 46, 56, 66, 76, 86\}$.
2. For every affine plane $\sigma$, its plane type $j_\sigma$ is an integer satisfying $1 \le j_\sigma \le 7$; equivalently, every affine plane contains between $10$ and $70$ lines of $L$ (inclusive, in multiples of $10$).
3. For every parallel class of 9 affine planes, the multiset of their 9 plane types is one of the 12 multisets listed in Table 2.
4. Every one of the 91 directions in $AG(3,9)$ contains exactly $36$ lines of $L$; furthermore, for every parallel class of 9 planes and every one of the 10 line directions parallel to those planes, there are altogether $36$ lines of $L$ in that direction distributed across those 9 planes.

**Lemma 4.2**
Let $(L, k)$ be a class in $AG(3,9)$ with parameter $x = 36$ such that the function $k$ takes on exactly two distinct values across the 729 points. Then:
- Those two values are $-1$ and $2$, achieved on $378$ points and $351$ points, respectively.
- Defining $X = \{P : k_P = 2\}$, every affine line of $AG(3,9)$ intersects $X$ in either $3$ or $6$ points.
- For every affine plane $\sigma$, its plane type $j_\sigma$ is either $3$ or $6$.

**Table 2**
This table displays the 12 multisets of 9 integers (written in non-increasing order) that have sum $36$, sum of squares $162$, and all entries in $\{1, 2, 3, 4, 5, 6, 7\}$. These represent the 12 admissible plane-type profiles for any parallel class of 9 planes in a class of parameter $36$ (the table notes these are moment-admissible multisets and does not claim they are actually realised):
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

**Remark 4.3**
If $(L, k)$ is a class of parameter $36$ in $AG(3,9)$, then by Lemma 2.11, assigning weight $k_P / 9$ to each affine point $P$ and weight $0$ to each point of the plane at infinity $H_\infty$ turns $L$ into a Cameron–Liebler line class of $PG(3,9)$ with parameter $36$. Equivalently, by Lemma 2.9, every point of $H_\infty$ has degree $36$ and every affine point $P$ has degree $36 + 10 k_P$. Furthermore, by [AG39B, Lemma 2.3(c)], taking the union $L \cup \text{Line}(H_\infty)$ of $L$ with all $91$ lines lying in $H_\infty$ yields a Cameron–Liebler line class of $PG(3,9)$ with parameter $37$. The remark notes that nothing in this paper decides whether a class of parameter $36$ or $37$ exists in $PG(3,9)$.

**Lemma 5.1**
Cited from [AG39B, Appendix A]: Every subgroup of prime order in the collineation group $A\Gamma L(3,9)$ of $AG(3,9)$ is conjugate in $A\Gamma L(3,9)$ to one of twelve specific subgroups, which are generated respectively by the following twelve transformations of $v \in GF(9)^3$:
1. $v \mapsto -v$ (with $365$ point orbits, $3731$ line orbits, $455$ plane orbits)
2. $\operatorname{diag}(-1, -1, 1)$ (with $369$ point orbits, $3731$ line orbits, $419$ plane orbits)
3. $\operatorname{diag}(-1, 1, 1)$ (with $405$ point orbits, $3771$ line orbits, $455$ plane orbits)
4. $v \mapsto v^3$, the componentwise Frobenius map of $GF(9)$ (with $378$ point orbits, $3744$ line orbits, $429$ plane orbits)
5. $v \mapsto v + e_1$ (with $243$ point orbits, $2511$ line orbits, $333$ plane orbits)
6. $v \mapsto v + v_3 e_1$ (with $297$ point orbits, $2565$ line orbits, $333$ plane orbits)
7. $v \mapsto v + v_3 e_1 + e_2$ (with $243$ point orbits, $2511$ line orbits, $279$ plane orbits)
8. $v \mapsto v + v_3 e_1 + e_3$ (with $243$ point orbits, $2457$ line orbits, $279$ plane orbits)
9. $v \mapsto J_3 v$, where $J_3$ is the $3 \times 3$ regular unipotent matrix (with $249$ point orbits, $2463$ line orbits, $279$ plane orbits)
10. $B \oplus 1$, where $B \in GL(2,9)$ is an element of order $5$ (with $153$ point orbits, $1475$ line orbits, $171$ plane orbits)
11. $v \mapsto \omega^{104} v$, where $\omega$ is a Singer element of $GL(3,9)$ (with $105$ point orbits, $1053$ line orbits, $117$ plane orbits)
12. $v \mapsto \omega^{56} v$, where $\omega$ is a Singer element of $GL(3,9)$ (with $57$ point orbits, $567$ line orbits, $63$ plane orbits)
Here $v_3$ denotes the third coordinate of $v$. (`AMBIGUOUS: The precise matrices/elements for B, J_3, and the Singer element \omega, as well as the standard basis vectors e_1, e_2, e_3 and the field representation of GF(9) determining whether v_3 is in GF(3) or GF(9), are not specified in the text, though up to conjugacy in A\Gamma L(3,9) the subgroup classes are fixed by [AG39B, Appendix A].`)

**Proposition 5.2**
There does not exist any class $(L, k)$ in $AG(3,9)$ with parameter $x = 36$ that is invariant under a point reflection $v \mapsto 2c - v$ (for any center $c \in AG(3,9)$).

**Proposition 5.3**
There does not exist any class $(L, k)$ in $AG(3,9)$ with parameter $x = 36$ that is invariant under an involution of $AG(3,9)$ fixing an affine line $A$ pointwise and acting as multiplication by $-1$ on a complementary direction plane (which in coordinates is represented by $\operatorname{diag}(-1, -1, 1)$).

**Corollary 5.4**
There does not exist any class $(L, k)$ in $AG(3,9)$ with parameter $x = 36$ that is invariant under an element $g \in A\Gamma L(3,9)$ of order $4$ whose square $g^2$ is either a point reflection or a conjugate of $\operatorname{diag}(-1, -1, 1)$ (for example, $v \mapsto \omega^{182} v$, whose square is $v \mapsto -v$).

**Theorem 5.5**
No class $(L, k)$ in $AG(3,9)$ with parameter $x = 36$ is invariant under any point reflection or under any conjugate of $\operatorname{diag}(-1, -1, 1)$ in $A\Gamma L(3,9)$. Consequently, if a class with parameter $x = 36$ has a non-trivial stabiliser in $A\Gamma L(3,9)$, that stabiliser must contain a subgroup conjugate to at least one of the ten prime-order subgroups listed in Table 3 with status "not decided".

**Table 3**
This table summarizes the 12 SAT instances (encoding the existence of a class with parameter $x = 36$ using vertical flags, point line sums, and quotienting by the orbits of each of the 12 prime-order groups of Lemma 5.1) referenced in Theorem 5.5, giving for each its record name ("class"), generator, group order, number of Boolean variables ("vars"), number of clauses, and SAT-solver status:
1. `neg`: generator $-v$, order $2$, $1,014,543$ vars, $15,917,899$ clauses, status: `UNSAT`.
2. `homology`: generator $\operatorname{diag}(-1,-1,1)$, order $2$, $994,159$ vars, $15,825,307$ clauses, status: `UNSAT`.
3. `line2`: generator $\operatorname{diag}(-1,1,1)$, order $2$, $1,014,127$ vars, $16,039,371$ clauses, status: `not decided`.
4. `baer`: generator $v \mapsto v^3$, order $2$, $1,000,310$ vars, $15,892,929$ clauses, status: `not decided`.
5. `trans`: generator $v \mapsto v+e_1$, order $3$, $698,075$ vars, $10,782,675$ clauses, status: `not decided`.
6. `tv`: generator $v \mapsto v+v_3 e_1$, order $3$, $844,577$ vars, $12,123,171$ clauses, status: `not decided`.
7. `tvb2`: generator $v \mapsto v+v_3 e_1+e_2$, order $3$, $815,795$ vars, $11,824,821$ clauses, status: `not decided`.
8. `tvb3`: generator $v \mapsto v+v_3 e_1+e_3$, order $3$, $805,265$ vars, $11,620,107$ clauses, status: `not decided`.
9. `j3`: generator $J_3 v$, order $3$, $796,553$ vars, $11,569,131$ clauses, status: `not decided`.
10. `ord5`: generator $B \oplus 1$, order $5$, $394,319$ vars, $6,262,459$ clauses, status: `not decided`.
11. `ord7`: generator $\omega^{104} v$, order $7$, $417,923$ vars, $5,567,523$ clauses, status: `not decided`.
12. `ord13`: generator $\omega^{56} v$, order $13$, $305,117$ vars, $3,638,523$ clauses, status: `not decided`.

---

### Undefined Terms and Notations Used in the Text

1. **$AG(3,9)$ and $PG(3,9)$**: Three-dimensional affine and projective spaces over the finite field $GF(9)$ of 9 elements (basic incidence counts are recalled, but the spaces themselves are not defined from scratch).
2. **Projective completion / plane at infinity $H_\infty$ / $\text{Line}(H_\infty)$**: The embedding of $AG(3,9)$ into $PG(3,9)$ by adjoining the hyperplane at infinity $H_\infty$, and the set $\text{Line}(H_\infty)$ of 91 lines contained in $H_\infty$.
3. **Cameron–Liebler line class of $PG(3,q)$ (and weight form $w_P$, degree $d_P$ in $PG(3,9)$)**: Referred to via external citations [DMSS20] and [AG39B, Lemma 2.1, Lemma 2.3(c), §9] without stating the full projective definition.
4. **Line spread / affine spread / spread definition of affine Cameron–Liebler line classes**: Referenced from [DMSS20, Definition 3.1] (parenthetically noted as $729/9 = 81$ lines partitioning the point set).
5. **Parallel class of planes**: Used in Lemma 2.8 and Theorem 4.1 (whereas "direction" is defined as "a parallel class of lines", a parallel class of planes is only implicitly described in the proof of Lemma 2.8 as 9 planes partitioning the points).
6. **Set of type $(3,6)$ and "heavy lines"**: Partially described in §1 as a set $X$ of 351 points meeting every affine line in 3 or 6 points, with its 3276 "heavy lines" (implicitly the lines meeting $X$ in 6 points, though "heavy line" is not explicitly defined).
7. **Index ($k_P$)**: The integer value assigned to a point $P$ by the function $k$ in Definition 2.1; called "the index $k_P$" in §1 and Lemma 2.2 without a formal naming definition.
8. **Plane type ($j_\sigma$)**: Defined operationally in Lemma 2.5 as the number of class lines of $\sigma$ in each of its ten directions (so $\sum_{P \in \sigma} k_P = 9 j_\sigma$), and called "plane type" in §1 and Lemma 2.5's label.
9. **Profile**: Used in §1, Lemma 2.8's label, and Table 2 to mean the multiset of 9 plane types $\{j_1, \dots, j_9\}$ of a parallel class of planes.
10. **Flag / vertical flag**: Used in Lemma 2.6 ("flag identity"), §2 ("vertical flag rows $k_P + j_\sigma$"), and Table 3 ("vertical flags") to refer to an incident point-plane pair $(P, \sigma)$ with $P \in \sigma$.
11. **$[ \text{condition} ]$ (Iverson bracket)**: Used in the proof of Proposition 5.3 as $10[k_P \text{ odd}]$ to denote $1$ if $k_P$ is odd and $0$ if $k_P$ is even.
12. **$A\Gamma L(3,9)$ and $GL(3,9)$ / $GL(2,9)$**: The affine semilinear group and general linear groups over $GF(9)$.
13. **Invariance / stabiliser of a class under a group action**: How collineations in $A\Gamma L(3,9)$ act on a class $(L, k)$ (preserving $L$ and satisfying $k_{g(P)} = k_P$) is used in §5 without an explicit definition.
14. **Standard basis vectors $e_1, e_2, e_3$, third coordinate $v_3$, regular unipotent matrix $J_3$, element $B \in GL(2,9)$ of order 5, and Singer element $\omega \in GL(3,9)$**: Used in Lemma 5.1 and Table 3 without specifying the exact matrices, basis, or minimal polynomial of $\omega$.
15. **Homology / half-turn / point reflection**: Geometric names for specific collineations in $A\Gamma L(3,9)$.
16. **SAT / constraint / coding-theoretic terminology**: "SAT encoding E1", "integer model E2", "order-encoded variables", "orbit quotient", "CDCL solver", "s-line", "cube-level normal-form search", "AG39's own cube", "B-set cube", "vertical quotient", and "dual of the ternary line code".

I read only the text of this message.
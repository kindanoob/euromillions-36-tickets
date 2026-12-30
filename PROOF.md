# Why 35 tickets are not enough, and 36 are

This page explains the whole proof. It uses only counting, and nine small facts that a computer search settles in a few minutes. The programs are in this folder.

- [1. The question](#1-the-question)
- [2. First steps](#2-first-steps)
- [3. Nine computer facts](#3-nine-computer-facts)
- [4. Four lemmas](#4-four-lemmas)
- [5. Some number is on at most two tickets](#5-some-number-is-on-at-most-two-tickets)
- [6. Every number is on at least three tickets](#6-every-number-is-on-at-least-three-tickets)
- [7. Why the search misses nothing](#7-why-the-search-misses-nothing)
- [8. Checks and credits](#8-checks-and-credits)

## 1. The question

A *ticket* is a set of 5 numbers from 1 to 50, and so is a *draw*. These are the main numbers of EuroMillions and also of Eurojackpot. The extra numbers of these games play no role here.

> **Theorem.** There are 36 tickets such that every draw shares at least two numbers with one of them. With 35 tickets this is impossible.

In the usual notation this is L(50, 5, 5, 2) = 36. That 36 tickets are enough was known before. As far as we know, the second sentence is new. The [README](README.md#what-was-known-before) lists the earlier work.

**36 tickets are enough.** Here are 36 tickets, also in [tickets.txt](tickets.txt):

```
 1  2  6  9 14      1  3  5  8 10      1  4  7 12 13      1 11 19 24 25
 2  3  7 12 14      2  4  5 10 13      2  6  8 11 12      3  4  9 11 13
 3  6  7  8  9      4  6  8 13 14      5  6  9 10 12      5  7 10 11 14
15 16 17 19 23     15 16 18 21 25     15 16 20 22 24     17 18 21 23 24
17 20 22 23 25     18 19 20 21 22     26 27 29 30 37     26 28 30 31 38
26 30 32 34 35     26 30 33 36 39     27 28 29 31 36     27 29 32 34 39
27 33 35 38 39     28 31 32 33 34     28 31 35 37 39     29 33 35 37 38
32 34 36 37 38     35 36 42 44 47     40 41 42 46 48     40 43 44 46 49
40 45 46 47 50     41 43 47 48 49     41 44 45 48 50     42 43 45 49 50
```

![The numbers 1 to 50 in four groups, and a draw with two numbers in the same group](groups.svg)

Split the numbers into the four groups 1–14, 15–25, 26–39 and 40–50. Any two numbers of the same group are together on some ticket, which can be checked by hand. Among 5 drawn numbers two are in the same group, so some ticket has both.

The rest of this page shows that 35 tickets are not enough.

## 2. First steps

Suppose that 35 tickets are enough. We call the 50 numbers *points*. Two different points are *joined* if some ticket contains both. A set of points is *independent* if no two of its points are joined, and a *clique* if any two are joined. The tickets are enough exactly if

> **(1)** no five points are independent.

For a point x we use:

- r(x) is the number of tickets with x.
- N[x] is the set of x and all points joined to x.
- def(x) = 13 − |N[x]|.

Each ticket through x has 4 other points, so |N[x]| ≤ 4r(x) + 1. So def(x) is at least 0, 4, 8 if r(x) = 3, 2, 1, and it is 12 if r(x) = 0. If r(x) = 3, then def(x) counts the *wasted places* of x: the 12 other places on its tickets reach 12 − def(x) different points.

A point is *low* if r(x) ≤ 3. Let S be the set of low points. For every point x let δ(x) = max(4 − r(x), 0). The number max(r(x) − 4, 0) is called the *extras* of x. For a set A let δ(A) be the sum of δ(x) over A, and let g be the sum of the extras of all points. The sum of all r(x) is 35 · 5 = 175 = 4 · 50 − 25, so

> **(2)** δ(S) = 25 + g.

## 3. Nine computer facts

Let C be a clique with v points. The parts of the tickets inside C are sets of at most 5 points that cover all pairs of C, and their total size is the sum of r(x) over C. A search shows that such sets do not exist in the following cases. In Facts 6 to 8 some sets are *marked*. A marked set has at most 4 points, some may be empty, and every point lies in a marked set.

| Fact | points v | total size at most | marked sets |
|---|---|---|---|
| 1 | 12 | 42 | none |
| 2 | 13 | 47 | none |
| 3 | 15 | 63 | none |
| 4 | 16 | 70 | none |
| 5 | 17 | 77 | none |
| 6 | 14 | 56 | 8 |
| 7 | 14 | 57 | 7 |
| 8 | 15 | 64 | 6 |

**Fact 9.** There are no such sets with v = 14, total size at most 58, and two collections of at most six of the sets, so that each collection reaches every point and the size of a set plus the number of collections that contain it is at most 5.

[Section 7](#7-why-the-search-misses-nothing) describes the search. The bounds in Facts 1 to 5 are best possible: with one more in total size the search finds such sets.

**Lower bounds.** In a clique with v points every point lies on at least ⌈(v − 1)/4⌉ tickets, where ⌈ ⌉ means rounded up. Let s(v) = 43, 48, 64, 71, 78 for v = 12, 13, 15, 16, 17, and let s(v) = v · ⌈(v − 1)/4⌉ for all other v. By Facts 1 to 5 the sum of r(x) over a clique with v points is at least s(v). If no point of the clique is low, its extras are at least X(v) = max(0, s(v) − 4v). So

| v | up to 14 | 15 | 16 | 17 | 18 to 21 | 22 and more |
|---|---|---|---|---|---|---|
| X(v) | 0 | 4 | 7 | 10 | v | at least 2v |

## 4. Four lemmas

> **Lemma 1.** Let C be a clique with c points, all with r = 3. Then c ≤ 11. If c ≥ 8, some point of C has def ≥ 1. If c ≥ 10, some point of C has def ≥ 2.

*Proof.* A clique of 12 points with r = 3 has total size 36 < 43. So c ≤ 11. A *trace* is the part of a ticket inside C. If two points of C are together on more than one ticket, we call them a *repeated pair*. Each repetition wastes a place of both.

*Let c ≥ 8, and suppose no point of C wastes a place.* Then no pair is repeated. Let L be a trace and z a point of C outside L. Each of the 3 tickets through z has at most one point of L, so L has at most 3 points. Then a point of C is joined to at most 3 · 2 = 6 others in C, but it must be joined to c − 1 ≥ 7.

*Let c ≥ 10, and suppose every point of C wastes at most one place.* Then a point is in at most one repeated pair, and such a pair is together on exactly two tickets. So the repeated pairs inside a trace L have no common points. Let z be a point of C outside L. A ticket through z has at most 2 points of L, since three points a, b, c would give the repeated pairs ab and ac. If it has two, they are a repeated pair and the ticket is the second ticket of this pair.

- *L has 5 points.* L has at most 2 repeated pairs, and the 3 tickets through z must reach 5 points. So z is on the second tickets of two pairs. This holds for all c − 5 ≥ 5 points z, so one ticket has at least 2 + 5 points, which is impossible. So no trace has 5 points.
- *L has 4 points.* The 3 tickets through z must reach 4 points, so z is on the second ticket of a repeated pair of L. There are at most two such tickets. Each has at most 4 points of C, two of them in L. So there are at most 4 points z, but c − 4 ≥ 6.

So all traces have at most 3 points, and a point is joined to at most 6 others in C, but it must be joined to c − 1 ≥ 9. ∎

> **Lemma 2.** Let A be a set of low points without points with r ≤ 1 and with at least one point with r = 2. Suppose every point of A with r = 2 is joined to all other points of A. Then δ(A) ≤ 14, and A has at most 7 points with r = 2.

*Proof.* Let c be the number of points of A, and k the number of those with r = 2. Then δ(A) = c + k and c ≤ 9. For c ≤ 7 both claims are clear. Let c be 8 or 9, let a be a point of A with r(a) = 2, and let P and Q be its tickets. They contain all of A, so at most 10 − c points of A are in both. Suppose there are points b in A, on P but not on Q, and b′ in A, on Q but not on P, both with r = 2. The second ticket of b must contain all points of A that are on Q but not on P, also b′. So it is the second ticket of b′, and it contains all points of A that are on P but not on Q too. Together these are at least c − (10 − c) ≥ 6 points, which is impossible. So all points of A with r = 2 are on P or all are on Q. This gives k ≤ 5 and c + k ≤ 14. ∎

> **Lemma 3.** Let W be a set of v ≥ 30 points, none of them low, without three independent points. Then its extras are at least Y(v), where Y(v) = 1, 3, 5, 7 for v = 30, 31, 32, 33, and Y(v) = 8 for v ≥ 34.

*Proof.* If r ≥ 5 on all of W, the extras are at least v. Otherwise let z be a point of W with r(z) = 4. The points of W outside N[z] form a clique, because two unjoined ones would be independent together with z. It has at least v − 17 points. For v ≥ 33 its extras are at least 7, and for v ≥ 34 at least 10.

*v = 30 with no extras and v = 31 with at most 2 extras.* Remove the i points with r ≥ 5, where i = 0 or i ≤ 2. In the graph of the unjoined pairs on the other n = v − i points there is no triangle, and every point has at least n − 17 neighbours. This is 13 for n = 30 when v = 30, and 14, 13, 12 for n = 31, 30, 29 when v = 31. It is always more than 2n/5. By a theorem of [Andrásfai, Erdős and Sós](https://doi.org/10.1016/0012-365X%2874%2990133-2) (1974) the points of such a graph can be split into two parts without neighbours inside a part. Here the two parts are cliques. One of them has at least 15 points, all with r = 4, but X(15) = 4.

*v = 32 with at most 4 extras.* For every z in W with r(z) = 4 the points of W outside N[z] form a clique with at least 15 points. It needs at least 4 extras, so there are exactly 4, and all points of W with r ≥ 5 are in this clique. Take one such point y. No point with r = 4 is joined to y. So the points with r = 4, at least 28 of them, form a clique without extras. This is impossible. ∎

### Stars

Let J = {x<sub>1</sub>, …, x<sub>j</sub>} be an independent set of low points that is not contained in a larger independent set of low points. By (2) there are low points, and by (1) 1 ≤ j ≤ 4. We use the following notation.

- The *star* of x<sub>i</sub> is N[x<sub>i</sub>], and d<sub>i</sub> = def(x<sub>i</sub>). So the star has 13 − d<sub>i</sub> points.
- An *overlapped* point is a point in more than one star. Let q be the number of overlapped points and o<sub>i</sub> the number of those in star i. Let w be the sum of (number of its stars − 1) over all overlapped points. So q ≤ w. An overlapped point is on at least 2 tickets, because no ticket contains two of the x<sub>i</sub>. So it has δ ≤ 2.
- P<sub>i</sub> is the set of the m<sub>i</sub> = 13 − d<sub>i</sub> − o<sub>i</sub> points that are only in star i, and S<sub>i</sub> is the set of low points in P<sub>i</sub>. Note that x<sub>i</sub> is in S<sub>i</sub>.
- V is the set of the points outside all stars, and v is their number. No point of V is low, as J cannot be enlarged. By (1), V has no 5 − j independent points. So V is empty for j = 4 and a clique for j = 3, and for j = 2 it has no three independent points, as in Lemma 3.

![Three stars around x1, x2 and x3, and the set V of the points outside them. Any two points of V are joined. Two unjoined points u and u′ in one star: every point z of V is joined to u or to u′](stars.svg)

The picture shows the main case with three stars. With D = d<sub>1</sub> + … + d<sub>j</sub> we get

> **(3)** v = 50 − 13j + D + w.

**Choice of J.** If all low points have r = 3, take an independent set J of low points with as many points as possible. If there are points with r ≤ 2, consider only the independent sets of low points that contain a point with r ≤ 2, take J with as many points as possible among them, and let x<sub>1</sub> be a point of J with r ≤ 2. In both cases, if several of the sets considered have this largest number of points, take one of them with the largest D.

> **Lemma 4.** For this J we have δ(S<sub>i</sub>) ≤ 7 + 2d<sub>i</sub>. If S<sub>i</sub> has a point with r ≤ 2, then δ(S<sub>i</sub>) ≤ 15 and δ(S<sub>i</sub>) ≤ 6 + 2d<sub>i</sub>. If all low points have r = 3, or if i ≥ 2, then S<sub>i</sub> is a clique.

*Proof.* Points of S<sub>i</sub> are joined to no x<sub>h</sub> with h ≠ i. So we can replace x<sub>i</sub> by one point of S<sub>i</sub>, or by two unjoined points of S<sub>i</sub>, and get an independent set again. The second is not possible if the new set is allowed in our choice, because it is larger. This gives the last claim. It also shows, for i = 1 too, that *every point of S<sub>i</sub> with r ≤ 2 is joined to all other points of S<sub>i</sub>*. Replacing x<sub>i</sub> by one point u of S<sub>i</sub> shows d<sub>i</sub> ≥ def(u), if the new set is allowed. This is so if r(u) ≤ 2, if i ≥ 2, or if all low points have r = 3.

- All points of S<sub>i</sub> have r = 3. Then S<sub>i</sub> is a clique, because this happens only if i ≥ 2 or if all low points have r = 3. By Lemma 1, δ(S<sub>i</sub>) = |S<sub>i</sub>| is at most 7, or at most 9 with d<sub>i</sub> ≥ 1, or at most 11 with d<sub>i</sub> ≥ 2.
- The least r in S<sub>i</sub> is 2. Then d<sub>i</sub> ≥ 4, and Lemma 2 gives δ(S<sub>i</sub>) ≤ 14.
- The least r in S<sub>i</sub> is 1. Then d<sub>i</sub> ≥ 8, and S<sub>i</sub> is part of one ticket, so δ(S<sub>i</sub>) ≤ 5 · 3 = 15.
- There is a point with r = 0 in S<sub>i</sub>. It is joined to no other point, so S<sub>i</sub> has only this point, δ(S<sub>i</sub>) = 4 and d<sub>i</sub> = 12. ∎

## 5. Some number is on at most two tickets

Here d<sub>1</sub> ≥ 4, and Lemma 4 gives δ(S<sub>1</sub>) ≤ 6 + 2d<sub>1</sub>. By (2) and Lemma 4,

> **(4)** 25 + g = δ(S) ≤ 7j − 1 + 2D + 2q.

**Four stars.** They have at most 9 + 3 · 13 = 48 points, but V is empty. Impossible.

**Three stars.** By (3), v = 11 + D + w ≥ 15. The right side of (4) is at most 20 + 2D + 2w = 2v − 2, and g ≥ X(v). But 25 + X(v) > 2v − 2 for all v ≥ 15: for v = 15, 16, 17 this is 29 > 28, 32 > 30 and 35 > 32, for 18 ≤ v ≤ 21 it is 25 + v > 2v − 2, and for v ≥ 22 it is clear. Impossible.

**Two stars.** Now v = 24 + D + q, and (4) says 25 + g ≤ 13 + 2D + 2q = 2v − 35.

- For v ≤ 29 the right side is at most 23.
- For v = 30, 31, 32, 33 it is 25, 27, 29, 31, but by Lemma 3 the left side is at least 26, 28, 30, 32.
- For v ≥ 34 the left side is at least 33. We show that δ(S) is at most 32. For this it is enough that δ(S<sub>i</sub>) + q ≤ 16, because all overlapped points are in both stars and have δ ≤ 2. We have |S<sub>i</sub>| + q ≤ 13 − d<sub>i</sub>. If all points of S<sub>i</sub> have r = 3, then δ(S<sub>i</sub>) + q ≤ 13. If the least r in S<sub>i</sub> is 2, then δ(S<sub>i</sub>) = |S<sub>i</sub>| + k, where k ≤ 7 is the number of points with r = 2, and |S<sub>i</sub>| + q ≤ 9. If it is 1, then |S<sub>i</sub>| + q ≤ 5 and δ(S<sub>i</sub>) + q ≤ 15. If it is 0, then δ(S<sub>i</sub>) + q = 4.

Impossible.

**One star.** Then S = S<sub>1</sub>, and δ(S) ≤ 15 by Lemma 4. Impossible.

## 6. Every number is on at least three tickets

Now all low points have r = 3 and δ = 1. So |S| = 25 + g, and

> **(5)** 25 + g ≤ |S<sub>1</sub>| + … + |S<sub>j</sub>| + q.

**One star.** S = S<sub>1</sub> is a clique, so |S| ≤ 11. Impossible.

**Two stars.** As |S<sub>i</sub>| + q + d<sub>i</sub> ≤ 13, the right side of (5) is at most 26 − D − q. So D + q ≤ 1. By Lemma 4 the right side is also at most 14 + 2D + q ≤ 16. Impossible.

**Private parts that are cliques.** Suppose P<sub>i</sub> is a clique, and let g<sub>i</sub> be the sum of its extras. Its total size is 4m<sub>i</sub> − |S<sub>i</sub>| + g<sub>i</sub> ≥ s(m<sub>i</sub>). With Lemma 4 we get

> **(6)** |S<sub>i</sub>| − g<sub>i</sub> ≤ u<sub>i</sub>, where u<sub>i</sub> is the smallest of 7 + 2d<sub>i</sub>, m<sub>i</sub> and 4m<sub>i</sub> − s(m<sub>i</sub>).

In particular u<sub>i</sub> = 4 for d<sub>i</sub> + o<sub>i</sub> = 0 and u<sub>i</sub> = 5 for d<sub>i</sub> + o<sub>i</sub> = 1. The other values that we need are

| (d<sub>i</sub>, o<sub>i</sub>) | (2,0) | (1,1) | (0,2) | (3,0) | (2,1) | (1,2) | (0,3) |
|---|---|---|---|---|---|---|---|
| u<sub>i</sub> | 11 | 9 | 7 | 10 | 10 | 9 | 7 |

If all P<sub>i</sub> are cliques, then (5) gives u<sub>1</sub> + … + u<sub>j</sub> + q ≥ 25 + g − (g<sub>1</sub> + … + g<sub>j</sub>) ≥ 25.

**Four stars.** V is empty, so D + w = 2 by (3). Two unjoined points of P<sub>i</sub> would be independent together with the three other x<sub>h</sub>, which contradicts (1). So all P<sub>i</sub> are cliques. The largest values of u<sub>1</sub> + … + u<sub>4</sub> + q over all d<sub>i</sub> and all overlaps with D + w = 2 are as follows. "Double" and "triple" mean an overlapped point in two or three stars.

| overlapped points | none | one double | one triple | two doubles |
|---|---|---|---|---|
| largest sum | 23 | 23 | 20 | 24 |
| for example | 11+4+4+4 | 9+5+4+4+1 | 5+5+5+4+1 | 7+7+4+4+2 |

All are below 25. Impossible.

### Three stars, the main case

V is a clique, and v = 11 + D + w. By (5) and Lemma 4,

> **(7)** 25 + X(v) ≤ 25 + g ≤ 21 + 2D + q ≤ 2v − 1 − w.

As 25 + X(v) > 2v − 1 for v ≤ 12 and for v ≥ 16 (for 16 and 17 this is 32 > 31 and 35 > 33), only v = 13, 14, 15 remain. Moreover g ≤ 2v − 26 < v, so V has a point with r = 4.

If u, u′ are two unjoined points of P<sub>i</sub>, then every z in V is joined to u or to u′. Otherwise u, u′, z and the two other x<sub>h</sub> would be independent. Such a pair u, u′ is called a *missing pair*. Neither point is x<sub>i</sub>. Let t<sub>i</sub> be the least number of points that must be removed from P<sub>i</sub> to leave a clique. For each z in V the points of P<sub>i</sub> joined to z have this property, so there are at least t<sub>i</sub> of them.

#### v = 13

By (7), g = 0, w = 0, D = 2, and all inequalities are equalities, so |S<sub>i</sub>| = 7 + 2d<sub>i</sub>. The d<sub>i</sub> are 2, 0, 0 or 1, 1, 0 in some order. If d<sub>i</sub> = 0, then P<sub>i</sub> has 13 points, 7 of them low. After removing one point, 12 points with at least 6 low ones would have total size at most 48 − 6 < 43. So t<sub>i</sub> ≥ 2. If d<sub>i</sub> = 1, then P<sub>i</sub> has 12 points, 9 of them low, with total size 39 < 43. So t<sub>i</sub> ≥ 1. In both cases t<sub>1</sub> + t<sub>2</sub> + t<sub>3</sub> ≥ 4.

As g = 0, each z in V is on 4 tickets, which have 16 other places. It is joined to the 12 other points of V and to at least 4 points in the stars. So these are 16 different points, and no pair with a point in V is on two tickets. If a ticket had 5 points in V, a point of V outside it would need 5 tickets. So each ticket has at most 4 points in V, and the 4 tickets through z have exactly 4, as they reach 12 others. Call these parts *lines*. If a point z of V is outside a line L, its 4 lines reach the 4 points of L, one each. So any two lines meet.

A point outside V is on at most one ticket that has points in V. Otherwise the lines of two such tickets meet in a point of V, and this point and the point outside V would be together on two tickets. So a missing pair u, u′ is joined to at most 4 + 4 points of V, but it must reach 13. Impossible.

#### v = 14 and v = 15

Let u, u′ be a missing pair in P<sub>i</sub>, and let e be the sum of the extras in V. The point u is on a ticket with x<sub>i</sub>, which has no point in V. So at most r(u) − 1 tickets join u to V. This is at most 3 plus the extras of u. So at most 6 + (g − e) tickets join u or u′ to V, and they reach all of V. Each has at most 4 points in V. So the parts of the tickets in V are sets as in Facts 6 to 8, with these tickets marked, and the total size is 4v + e.

**v = 15.** By (7), g = 4 and w = 0, and again |S<sub>i</sub>| = 7 + 2d<sub>i</sub> and D = 4. As X(15) = 4, all extras are in V. As |S<sub>i</sub>| ≤ 11, all d<sub>i</sub> ≤ 2, and so some d<sub>i</sub> is 2 and another is 1 or 2. The d<sub>i</sub> are 2, 2, 0 or 2, 1, 1. As in the case v = 13, a star with d<sub>i</sub> = 0 or d<sub>i</sub> = 1 and no extras has a missing pair. This gives six marked sets and total size 64, which contradicts Fact 8.

**v = 14.** Here D + w = 3, and (7) gives g ≤ 2 − w. *There is a missing pair.* Otherwise all P<sub>i</sub> are cliques. The largest values of u<sub>1</sub> + u<sub>2</sub> + u<sub>3</sub> + q over all d<sub>i</sub> and all overlaps with D + w = 3 are

| overlapped points | none | one double | one triple | two doubles | double and triple | three doubles |
|---|---|---|---|---|---|---|
| largest sum | 20 | 23 | 20 | 23 | 21 | 24 |
| for example | 11+5+4 | 9+9+4+1 | 9+5+5+1 | 9+7+5+2 | 7+7+5+2 | 7+7+7+3 |

All are below 25, a contradiction. So there is a missing pair.

- **e = 0.** Total size 56 and at most 6 + g ≤ 8 marked sets. This contradicts Fact 6.
- **e = 1.** Total size 57 and at most 6 + g − 1 ≤ 7 marked sets. This contradicts Fact 7.
- **e = 2.** As 2 = e ≤ g ≤ 2 − w, we have g = 2, w = q = 0 and D = 3, and the points in the stars have no extras. So 27 = 25 + g = |S<sub>1</sub>| + |S<sub>2</sub>| + |S<sub>3</sub>| ≤ 21 + 2D = 27. By Lemma 4 this is possible only if |S<sub>i</sub>| = 7 + 2d<sub>i</sub> for every i. As |S<sub>i</sub>| ≤ 11, the d<sub>i</sub> are 2, 1, 0 or 1, 1, 1 in some order. As before, each star with d<sub>i</sub> ≤ 1 has a missing pair. So there are two missing pairs in different stars. For each pair, at most 6 tickets join it to V. A ticket with points of both pairs has at most 3 points in V. So we have two collections as in Fact 9. Impossible.

This completes the proof. ∎

## 7. Why the search misses nothing

The program `search.cpp` represents each point by the list of the sets that contain it. If the total size of a family is less than the given number T, we can add unmarked single-point sets until it is exactly T. So it is enough to go through all ways to write T as a sum of the numbers r(x) in increasing order, with every r(x) ≥ ⌈(v − 1)/4⌉. Then it chooses the lists of the points one after another. Two lists must always have a common set.

**Order.** The sets are numbered, the marked ones first. We may assume that the lists of points with equal r are in lexicographic order, and that among sets of the same kind with the same points so far, the one with the smaller number is used first. In particular a new set gets the next free number. Both can be assumed together: write the points as rows and the sets as columns of a 0-1 table, and among all allowed orders of rows and columns take the one whose table, read row by row, is lexicographically largest. If one of the two rules failed, exchanging two rows or two columns would make it larger.

**Cutting off.** A point with r sets has 4r other places and needs v − 1 of them. So at most 4r − (v − 1) of its places can be lost to marks or to points that it has met before. Also, after each step every chosen point must have enough free places left in its sets to meet all later points. No limit for the number of sets has to be guessed: there are at most T nonempty ones.

**Fact 9.** The program takes the first collection as six marked sets. For each complete family that it finds, it tests whether at most six sets that still have a free place can reach all points. A set in both collections needs two free places. Sets are counted per ticket, so two tickets may give the same set, and a collection with fewer than six sets is filled up with empty ones. The families with total size 58 and one collection do exist, but none allows a second collection.

**Second method.** `sat_check.py` settles the same nine cases of the proof with a SAT solver. It is a separate program with a different way to split into cases. Instead of marked sets it has additional points outside V. A marked collection becomes two such points a and b, each with a limit for its number of tickets: 4 and 4 in Fact 6, 4 and 3 in Fact 7, 3 and 3 in Fact 8, and 3 and 3 for each of the two collections in Fact 9. This is the same question. Given the marked sets, we divide them between a and b and put the point into the free place. Conversely, the sets with a or b are the marked ones. Only the points of V count for the total size.

## 8. Checks and credits

`check.py` tests the 36 tickets against all 2,118,760 draws and checks the numerical bounds and the remaining cases of the counting in Sections 5 and 6. It runs the search for the nine facts, after comparing them with the list in Section 3 of this page. As a control it also runs six searches that must find something, and it tests what they find. The proof needs the computer only for the nine facts. The rest can be checked by hand.

The bound 7 + 2d<sub>i</sub> in Lemma 4, the idea behind the last part of Lemma 2 and `search.cpp` come from OpenAI Codex. The rest of the proof was found by Claude (Anthropic). The README describes [how AI was used](README.md#how-ai-was-used). No mathematician has reviewed the proof yet.

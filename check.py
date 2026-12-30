"""Checks the result. Needs Python 3.8 or newer and a C++ compiler (g++ or clang++).

    python check.py

1. The 36 tickets: every one of the 2,118,760 draws shares two numbers with a ticket.
2. The numerical bounds and the remaining cases of the counting in Sections 5 and 6 of PROOF.md.
3. The nine computer facts of Section 3 of PROOF.md, with search.cpp. The list is first compared with PROOF.md.
It takes a few minutes and ends with ALL CHECKS PASSED, or stops with an error.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))


def need(ok, text):
    if not ok:
        sys.exit("CHECK FAILED: " + text)


# ---------------------------------------------------------------- 1. the tickets
def read_tickets(text):
    tickets = [tuple(map(int, line.split())) for line in text.splitlines() if line.strip()]
    for t in tickets:
        need(len(t) == 5 and len(set(t)) == 5 and all(1 <= x <= 50 for x in t), "bad ticket %s" % (t,))
    return tickets


def missed_draws(tickets):
    """Number of draws that share at most one number with every ticket."""
    pairs = {frozenset(p) for t in tickets for p in combinations(t, 2)}
    apart = [[y for y in range(x + 1, 51) if frozenset((x, y)) not in pairs] for x in range(51)]

    def count(candidates, left):
        if left == 0:
            return 1
        return sum(count([y for y in candidates if y in near[x]], left - 1) for x in candidates)
    near = [set(a) for a in apart]
    return count(range(1, 51), 5)


def check_tickets():
    with open(os.path.join(HERE, "tickets.txt")) as f:
        tickets = read_tickets(f.read())
    need(len(tickets) == 36, "there must be 36 tickets")
    # directly from the definition
    masks = [sum(1 << x for x in t) for t in tickets]
    draws = bad = 0
    for d in combinations([1 << x for x in range(1, 51)], 5):
        m = d[0] | d[1] | d[2] | d[3] | d[4]
        draws += 1
        for t in masks:
            c = m & t
            if c & (c - 1):
                break
        else:
            bad += 1
    need(draws == 2118760 and bad == 0, "%d draws are missed" % bad)
    # the short reason: all pairs inside each of these groups are on a ticket
    pairs = {p for t in tickets for p in combinations(sorted(t), 2)}
    for a, b in ((1, 14), (15, 25), (26, 39), (40, 50)):
        need(all(p in pairs for p in combinations(range(a, b + 1), 2)), "group %d-%d" % (a, b))
    # does the check notice a missing ticket? (35 tickets are never enough)
    need(missed_draws(tickets) == 0, "the second count disagrees")
    need(all(missed_draws(tickets[:i] + tickets[i + 1:]) > 0 for i in range(36)), "a ticket can be left out")
    print("1. Tickets: all %d draws share two numbers with one of the 36 tickets." % draws)


# ---------------------------------------------------------------- 2. the counting
S = {12: 43, 13: 48, 15: 64, 16: 71, 17: 78}


def s(v):
    return S.get(v, v * ((v + 2) // 4))


def X(v):
    return max(0, s(v) - 4 * v)


def Y(v):
    return max({30: 1, 31: 3, 32: 5}.get(v, 0), min(v, X(v - 17)) if v > 17 else 0)


def private(kind, d, o):
    """All (size, total of 4 - r) for the private low points of a star with deficit d and o overlapped points.
    3: every r is 3.  2, 1, 0: the least r is 2, 1, 0."""
    out = set()
    for c in range(1, 14 - d - o):
        if kind == 3 and c <= 11 and d >= (c >= 8) + (c >= 10):
            out.add((c, c))
        if kind == 2 and d >= 4:
            for k in range(1, c + 1):
                if c <= 7 or k <= 5:
                    out.add((c, c + k))
        if kind == 1 and d >= 8 and c <= 5:
            out.add((c, 3 * c))  # an upper bound if some points have r > 1
        if kind == 0 and d == 12 and c == 1:
            out.add((c, 4))
    return out


def overlaps(j, limit):
    """Multisets of overlapped points as (o_1..o_j, number of points, ov)."""
    kinds = [k for size in range(2, j + 1) for k in combinations(range(j), size)]

    def go(i, o, q, ov):
        if i == len(kinds):
            yield tuple(o), q, ov
            return
        n = 0
        while ov + n * (len(kinds[i]) - 1) <= limit:
            yield from go(i + 1, [a + n * (e in kinds[i]) for e, a in enumerate(o)], q + n, ov + n * (len(kinds[i]) - 1))
            n += 1
    yield from go(0, [0] * j, 0, 0)


def deletions(size, low, spare):
    """Least number of points to delete so that the rest can be a clique with at most `spare` extras."""
    t = 0
    while size - t > 0 and 4 * (size - t) - min(size - t, max(0, low - t)) + spare < s(size - t):
        t += 1
    return t


def check_counting():
    for kind, d in product(range(4), range(13)):
        for c, w in private(kind, d, 0):
            need(w <= 7 + 2 * d - (kind < 3), "Lemma 4")
            need(w < 25, "one star")
    # two stars; every overlapped point lies in both
    for low in (True, False):
        extra = 2 if low else 1
        for d, e, q in product(range(13), repeat=3):
            v = 24 + d + e + q
            if v > 50:
                continue
            for k1 in ((0, 1, 2) if low else (3,)):
                for k2 in ((0, 1, 2, 3) if low else (3,)):
                    for (_, a), (_, b) in product(private(k1, d, q), private(k2, e, q)):
                        need(a + b + extra * q < 25 + Y(v), "two stars")
    # three stars: |V'| <= 15
    need([v for v in range(11, 51) if 2 * v - 1 >= 25 + X(v)] == [13, 14, 15], "three stars, sizes")
    need(not [v for v in range(15, 51) if 2 * v - 2 >= 25 + X(v)], "three stars with a point r <= 2")
    left = {}
    for o, q, ov in overlaps(3, 4):
        for d in product(range(5), repeat=3):
            v = 11 + sum(d) + ov
            if v > 15:
                continue
            for ch in product(*(private(3, a, b) for a, b in zip(d, o))):
                for g in range(X(v), sum(c for c, _ in ch) + q - 25 + 1):
                    need(g < v, "a point with r = 4")
                    t = [deletions(13 - a - b, c, g - X(v)) for a, b, (c, _) in zip(d, o, ch)]
                    if v == 13:
                        need(g == 0 and sum(t) == 4, "v = 13")
                    if v == 14 and g == 2:
                        need(sum(a > 0 for a in t) >= 2, "v = 14, g = 2")
                    if v == 15:
                        need(g == 4 and sum(t) >= 1, "v = 15")
                    left[v, g] = left.get((v, g), 0) + 1
    need(set(left) == {(13, 0), (14, 0), (14, 1), (14, 2), (15, 4)}, "three stars, what is left")
    # private parts that are all cliques: v = 14 with three stars, and four stars
    # keys: (w, q), so (1, 1) is one double, (2, 1) one triple, (2, 2) two doubles, (3, 2) double and triple, (3, 3) three doubles
    for j, total, table in ((3, 3, {(0, 0): 20, (1, 1): 23, (2, 1): 20, (2, 2): 23, (3, 2): 21, (3, 3): 24}),
                            (4, 2, {(0, 0): 23, (1, 1): 23, (2, 1): 20, (2, 2): 24})):
        best = {}
        for o, q, ov in overlaps(j, total):
            for d in product(range(4), repeat=j):
                if sum(d) + ov != total:
                    continue
                m = [13 - a - b for a, b in zip(d, o)]
                u = sum(min(7 + 2 * a, n, 4 * n - s(n)) for a, n in zip(d, m)) + q
                best[ov, q] = max(best.get((ov, q), 0), u)
        need(best == table and max(table.values()) < 25, "table for %d stars" % j)
    print("2. Counting: no case is left except those that Sections 3 and 6 treat.")


# ---------------------------------------------------------------- 3. the computer facts
# (points, total size) or (points, total size, marked sets). Fact 9 ends with 2 for its two collections of at most six sets.
FACTS = ((12, 42), (13, 47), (15, 63), (16, 70), (17, 77), (14, 56, 8), (14, 57, 7), (15, 64, 6), (14, 58, 6, 2))
# Searches that must find something: Facts 1 to 5 with one more in total size, and Fact 9 with only one collection.
CONTROLS = ((12, 43), (13, 48), (15, 64), (16, 71), (17, 78), (14, 58, 6))


def facts_of_the_proof():
    """The nine facts as printed in Section 3 of PROOF.md."""
    with open(os.path.join(HERE, "PROOF.md"), encoding="utf-8") as f:
        text = f.read()
    parts = text.split("\n## ")
    section = [p for p in parts if p.startswith("3. Nine computer facts")]
    need(len(section) == 1, "Section 3 of PROOF.md")
    rows = re.findall(r"^\| *(\d+) *\| *(\d+) *\| *(\d+) *\| *(none|\d+) *\|$", section[0], re.M)
    need([r[0] for r in rows] == list("12345678"), "the table of facts in PROOF.md")
    facts = [(int(v), int(t)) + (() if m == "none" else (int(m),)) for _, v, t, m in rows]
    ninth = re.findall(r"\*\*Fact 9\.\*\* There are no such sets with v = (\d+), total size at most (\d+), and two collections of at most six of the sets", section[0])
    need(len(ninth) == 1, "Fact 9 in PROOF.md")
    return tuple(facts) + ((int(ninth[0][0]), int(ninth[0][1]), 6, 2),)


def check_witness(args, lines):
    v, total, marked = (args + (0,))[:3]
    sets = [(l[0] == "*", set(map(int, l[1:].split()))) for l in lines]
    need(sum(m for m, _ in sets) == marked, "number of marked sets")
    need(all(len(b) <= 5 - m and b <= set(range(v)) for m, b in sets), "size of a set")
    need(sum(len(b) for _, b in sets) <= total, "total size")
    need(all(any(x in b and y in b for _, b in sets) for x, y in combinations(range(v), 2)), "a pair is missing")
    if marked:
        need(set().union(*(b for m, b in sets if m)) == set(range(v)), "marked sets")


def search(program, args):
    """Runs one search and returns True if it found a family (which is then tested)."""
    out = subprocess.run([program] + list(map(str, args)), check=True, stdout=subprocess.PIPE, universal_newlines=True).stdout.splitlines()
    head = re.match(r"v=(\d+) T=(\d+) marked=(\d+) mode=(\d+) (FOUND|NONE) ", out[0] if out else "")
    need(head, "search.cpp gave no answer for %s" % (args,))
    need(tuple(map(int, head.groups()[:4])) == (args + (0, 0))[:4], "search.cpp answered another question than %s" % (args,))
    if head.group(5) == "FOUND":
        check_witness(args, out[1:])
    return head.group(5) == "FOUND"


def check_search():
    printed = facts_of_the_proof()
    need(len(FACTS) == 9 and FACTS == printed, "the list FACTS is not the list of the nine facts in Section 3 of PROOF.md")
    need(CONTROLS == tuple((v, t + 1) for v, t in printed[:5]) + (printed[8][:3],), "the list CONTROLS")
    compiler = next((c for c in ("g++", "clang++", "c++") if shutil.which(c)), None)
    need(compiler, "parts 1 and 2 passed, but part 3 needs a C++ compiler (g++ or clang++)")
    proved, found = [], []
    with tempfile.TemporaryDirectory() as folder:
        program = os.path.join(folder, "search.exe")
        subprocess.run([compiler, "-std=c++17", "-O3", os.path.join(HERE, "search.cpp"), "-o", program], check=True)
        for number, args in enumerate(FACTS, 1):
            need(not search(program, args), "Fact %d is false" % number)
            proved.append(args)
            print("   Fact %d  %-15s nothing exists" % (number, args), flush=True)
        for args in CONTROLS:
            need(search(program, args), "the search %s must find something" % (args,))
            found.append(args)
            print("   control %-15s found and checked" % (args,), flush=True)
    need(tuple(proved) == printed and tuple(found) == CONTROLS, "not all searches were done")
    print("3. Computer facts: all nine hold. The six controls found what should exist.")


if __name__ == "__main__":
    check_tickets()
    check_counting()
    check_search()
    print("ALL CHECKS PASSED")

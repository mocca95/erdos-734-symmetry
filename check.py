"""Exact finite checks for the research note. Python 3.10+, no third-party packages."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial

if not __debug__:
    raise RuntimeError("Run without -O so assertions are active.")


def pairs(block):
    return set(combinations(sorted(block), 2))


def image(p, block):
    return frozenset(p[i] for i in block)


def designs(n):
    """Enumerate all labelled proper PBDs. A block larger than 2 is a choice.
    The unused pairs force the size-2 blocks. No ordering choices remain."""
    x = range(n)
    possible = [(frozenset(b), pairs(b)) for k in range(3, n)
                for b in combinations(x, k)]

    def extend(start, remaining, chosen):
        yield chosen | frozenset(map(frozenset, remaining))
        for i in range(start, len(possible)):
            block, edges = possible[i]
            if edges <= remaining:
                yield from extend(i + 1, remaining - edges, chosen | {block})

    yield from extend(0, pairs(x), frozenset())


def representatives(n):
    """Quotient by all relabellings using only the non-pair blocks as keys."""
    sample = set()
    perms = list(permutations(range(n)))
    count = 0
    for blocks in designs(n):
        count += 1
        key = frozenset(b for b in blocks if len(b) > 2)
        if key in sample:
            continue
        aut = []
        before = len(sample)
        for p in perms:
            test = frozenset(image(p, b) for b in key)
            sample.add(test)
            if test == key:
                aut.append(p)
        assert (len(sample) - before) * len(aut) == factorial(n)
        yield blocks, aut
    assert len(sample) == count


def orbits(items, group, action):
    left = set(items)
    while left:
        x = next(iter(left))
        orbit = {action(p, x) for p in group}
        assert x in orbit and orbit <= left
        yield orbit
        left -= orbit


def verify(n, blocks, group):
    X = set(range(n))
    g = len(group)
    assert len(set(group)) == g and tuple(range(n)) in group
    assert all(2 <= len(b) < n and b <= X for b in blocks)
    assert Counter(e for b in blocks for e in pairs(b)) == Counter(pairs(X))
    assert all(set(p) == X and {image(p, b) for b in blocks} == blocks
               for p in group)
    s_orbits = list(orbits(X, group, lambda p, x: p[x]))
    b_orbits = list(orbits(blocks, group, image))
    deg = [sum(x in b for b in blocks) for x in range(n)]
    e = [sum(p[x] == x for p in group) for x in range(n)]
    assert sum(e) == g * len(s_orbits)
    star = 1 + n / sum(F(1, d - 1) for d in deg)
    assert sum((d - star)**2 / (d - 1) for d in deg) <= len(blocks)
    # Check (1) with denominators cleared, including non-orbit subsets.
    subsets = s_orbits[:]
    if n <= 7:
        subsets += [set(a) for i in range(n+1) for a in combinations(X, i)]
    for S in subsets:
        s = len(S)
        assert sum((n*len(b & S) - s*len(b))**2 for b in blocks) == sum(
            (deg[x]-1)*(n*(x in S)-s)**2 for x in X)

    nontriv = [p for p in group if p != tuple(range(n))]
    stabilizers = {b: {p for p in group if image(p, b) == b} for b in blocks}
    # All large-block cutoffs. The split e_x > h uses integer arithmetic.
    Y = {x for x in X if e[x]**2 * n > g*g}
    for cutoff in sorted(set(map(len, blocks))):
        large = {b for b in blocks if len(b) >= cutoff}
        D = [sum(x in b for b in large) for x in X]
        fixed_blocks = fixed_flags = 0
        for p in nontriv:
            fixed = {x for x in X if p[x] == x}
            inv = {b for b in large if p in stabilizers[b]}
            fixed_blocks += len(inv)
            fixed_flags += sum(len(b & fixed) for b in inv)
            assert sum(len(pairs(b & fixed)) for b in inv) <= len(pairs(fixed))
            for x in X - fixed:
                assert sum(x in b for b in inv) <= 1
        assert fixed_blocks == sum(len(stabilizers[b])-1 for b in large)
        assert fixed_flags == sum(sum(p[x] == x for p in stabilizers[b])-1
                                  for b in large for x in b)
        cost = 0
        for O in b_orbits:
            b = next(iter(O))
            if b not in large:
                continue
            m, k = len(O), len(b)
            assert m * len(stabilizers[b]) == g
            r = [sum(x in t for t in O) for x in X]
            cost += sum(t*t for t in r)
            mu = F(m*k, n)
            assert sum(r) == n*mu
            for S in s_orbits:
                s = len(S)
                assert all(s*r[x] == m*len(b & S) for x in S)
                assert sum((r[x]-mu)**2 for x in S) == F(m, s)*sum(
                    (len(t & S)-F(s*k, n))**2 for t in O)
            a = round(mu)
            assert 0 <= a <= 2*mu
            assert n*abs(mu-a) <= 4*sum((r[x]-mu)**2 for x in X-Y) + sum(
                r[x]+a for x in Y)
            for x in b:
                if sum(p[x] == x for p in stabilizers[b]) == 1:
                    assert r[x] >= e[x]
        # Multiply the truncated stabilizer inequality by sqrt(n).
        # Exact comparison of A*sqrt(n) <= B via signs and squares.
        A = sum(e[x]*D[x] for x in X-Y)-cost
        B = g*(fixed_flags-sum(D[x] for x in Y))
        assert ((A <= 0 <= B) or (A >= 0 and B >= 0 and A*A*n <= B*B)
                or (A < 0 and B < 0 and A*A*n >= B*B))
    return len(b_orbits)


def grid(p, widths):
    """Restrict the affine plane to horizontal rows, preserving x-translations."""
    points = list(product(range(p), widths))
    index = {x: i for i, x in enumerate(points)}
    lines = [{i for i, (x, y) in enumerate(points) if x == a} for a in range(p)]
    lines += [{i for i, (x, y) in enumerate(points) if (y-a*x-b) % p == 0}
              for a, b in product(range(p), repeat=2)]
    group = [tuple(index[((x+t) % p, y)] for x, y in points) for t in range(p)]
    return len(points), frozenset(frozenset(b) for b in lines if len(b) >= 2), group


def binary(q):
    """Test one support per row in the binary collision model.

    Fixing the first row as the row with smallest size is allowed by
    translation. For every other row, each missing pair of the matching
    with row 0 forces both columns into that row. Every column can be
    missing in at most one row, so each pair occurs at least q-2 times.
    """
    assert q in (2, 4, 8)
    solutions = []
    def visit(rows):
        if len(rows) == q:
            solutions.append(tuple(rows))
            return
        a = len(rows)
        for row in range(1 << q):
            if a and row.bit_count() < rows[0].bit_count():
                continue
            def fits(b):
                for i in range(q):
                    j = i ^ a ^ b
                    mask = (1 << i) | (1 << j)
                    if ((row & mask) == mask) == ((rows[b] & mask) == mask):
                        return False
                return True
            if all(fits(b) for b in range(a)):
                visit(rows + [row])
    visit([])
    for rows in solutions:
        assert all(sum((u >> i) & 1 for u in rows) >= q-1 for i in range(q))
        for i, j in combinations(range(q), 2):
            assert sum(((u >> i) & (u >> j)) & 1 for u in rows) == q//2
    assert bool(solutions) == (q <= 4)
    return len(solutions)


def main():
    for q in (2, 4, 8):
        print(f"Binary supports q={q}, first row minimum: {binary(q)}")
    print("n  labelled  classes  min M  total block orbits")
    for n in range(3, 8):
        labelled = classes = total = 0
        optimum = n*n
        for blocks, group in representatives(n):
            labelled += factorial(n)//len(group)
            classes += 1
            total += verify(n, blocks, group)
            optimum = min(optimum, max(Counter(map(len, blocks)).values()))
        assert optimum == [3, 3, 4, 4, 6][n-3]
        print(n, labelled, classes, optimum, total)
    for p, rows in [(5, (0, 1, 3)), (7, (0, 1, 2, 4)), (11, (0, 2, 3, 5, 6, 8))]:
        n, blocks, group = grid(p, rows)
        print(f"Grid n={n}, translations={p}, block orbits={verify(n, blocks, group)}")
    # Negative controls for the design and the asserted action.
    n, blocks, group = grid(5, (0, 1, 3))
    for bad, action in [(blocks - {next(iter(blocks))}, group),
                        (blocks, group + [(1, 0, *range(2, n))])]:
        try:
            verify(n, bad, action)
        except AssertionError:
            continue
        raise RuntimeError("negative control accepted")
    print("Both negative controls rejected. All exact checks passed.")


if __name__ == "__main__":
    main()

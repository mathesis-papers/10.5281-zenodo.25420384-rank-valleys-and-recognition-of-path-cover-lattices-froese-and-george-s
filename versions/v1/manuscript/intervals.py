"""Check the pair projections and interval formula on four finite examples."""
from itertools import combinations, product
from math import prod, factorial


def partitions(n):
    if n == 0:
        yield ()
        return
    for p in partitions(n - 1):
        for label in range(max(p, default=-1) + 2):
            yield p + (label,)


def le(a, b):
    return all(x != y or u == v for (x, u), (y, v) in combinations(zip(b, a), 2))


def verify(weights, edges):
    # Put the incoming sets side by side in parent order.
    maps = {}
    for j, n in enumerate(weights):
        start = 0
        for i in range(j):
            if (i, j) in edges:
                maps[i, j] = [tuple(range(start, start + weights[i]))]
                start += weights[i]
        assert start <= n
    for j in range(len(weights)):
        for i in range(j):
            for k in range(i+1, j):
                for f in maps.get((i, k), []):
                    for g in maps.get((k, j), []):
                        maps.setdefault((i, j), []).append(tuple(g[t] for t in f))

    def compatible(a, b, pairs):
        return all(le(tuple(b[j][t] for t in f), a[i])
                   for i, j in pairs for f in maps.get((i, j), []))

    factors = [list(partitions(n)) for n in weights]
    families = [a for a in product(*factors) if compatible(a, a, edges)]
    families.sort(key=lambda a: sum(len(set(p)) for p in a))
    for i, j in combinations(range(len(weights)), 2):
        actual = {(a[i], a[j]) for a in families}
        expected = {(x, y) for x, y in product(factors[i], factors[j])
                    if compatible({i:x}, {j:y}, [(i,j)])}
        assert actual == expected
        assert ((factors[i][0], factors[j][-1]) not in actual) == ((i,j) in maps)
    below = [{i for i,a in enumerate(families) if all(map(le,a,b))}
             for b in families]
    total = zero = 0
    for i,a in enumerate(families):
        mu = {}
        for j,b in enumerate(families):
            if i not in below[j]:
                continue
            value = 1 if i == j else -sum(mu.get(k,0) for k in below[j] if k != j)
            mu[j] = value
            expected = int(compatible(a,b,edges))
            for x,y in zip(a,b):
                for block in set(x):
                    d = len({v for u,v in zip(x,y) if u == block}) - 1
                    expected *= (-1)**d * factorial(d)
            assert expected == value
            total += 1
            zero += value == 0
    print(weights, edges, len(families), total, zero)


verify([2, 2, 2], [(0,1), (1,2)])
verify([2, 3], [(0,1)])
verify([2, 2, 4], [(0,2), (1,2)])
verify([2, 2, 2, 4], [(0,1), (0,2), (1,3), (2,3)])

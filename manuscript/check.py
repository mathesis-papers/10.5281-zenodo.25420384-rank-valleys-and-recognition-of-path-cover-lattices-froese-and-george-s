"""Count valid path partitions for two chains bearing leaves."""
from itertools import product
from math import comb


def counts(m, n, h, l):
    parents = [[], [0], [0]]
    for size, leaves in [(m, h), (n, l)]:
        start = len(parents)
        parents.append([1, 2])
        parents.extend([[start+i] for i in range(size-1)])
        parents.extend([[start+size-1] for _ in range(leaves)])
    paths = [[(0,)]]
    for v in range(1, len(parents)):
        paths.append([p+(v,) for u in parents[v] for p in paths[u]])
    assert list(map(len, paths)) == [1]*3 + [2]*(m+n+h+l)
    edges = [(u, v) for v, pred in enumerate(parents) for u in pred]
    choices = []
    for group in paths:
        merged = (tuple(group),)
        discrete = tuple((path,) for path in group)
        choices.append([merged] if discrete == merged else [merged, discrete])
    ranks = [0]*(m+n+h+l+1)
    for family in product(*choices):
        if all(any(all(p+(v,) in upper for p in block) for upper in family[v])
               for u,v in edges for block in family[u]):
            ranks[sum(len(a)-1 for a in family)] += 1
    s = m+n
    assert sum(ranks) == (m+2**h)*(n+2**l)
    if m >= l and n >= h:
        for j in range(h+l+1):
            assert ranks[s+j] == comb(h+l,j) + sum(
                comb(h,i)+comb(l,i) for i in range(j+1,max(h,l)+1))
    print(m, n, h, l, sum(ranks), ranks)


for sizes in [(2,3,3,2),(2,4,3,2),(2,3,3,3),(3,3,3,3),(3,4,3,3),(4,4,3,3)]:
    counts(*sizes)

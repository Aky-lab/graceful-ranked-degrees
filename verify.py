"""Exact correspondence between ranked rainbow edge sets and diagonal prefixes."""
from itertools import product
from math import factorial


def degree_vector(n, edges):
    degrees = [0] * n
    for i, j in edges:
        degrees[i] += 1
        degrees[j] += 1
    return tuple(degrees)


def boundary(starts):
    return tuple((a, a+d) for d, a in enumerate(starts, 1))


def prefix_graph(starts):
    return {(i, i+d) for d, a in enumerate(starts, 1) for i in range(a)}


def predicted_prefix_degrees(degrees):
    remaining = len(degrees) - 2
    result = []
    for degree in degrees[:-1]:
        remaining -= degree - 1
        result.append(remaining)
    return tuple(result)


def connected(n, edges):
    adj = [[] for _ in range(n)]
    for i,j in edges:
        adj[i].append(j)
        adj[j].append(i)
    seen = {0}
    queue = [0]
    for i in queue:
        for j in adj[i]:
            if j not in seen:
                seen.add(j)
                queue.append(j)
    return len(seen) == n


def graphical(b):
    """Erdos-Gallai inequalities for a nonincreasing nonnegative sequence."""
    assert all(x>=y for x,y in zip(b,b[1:])) and min(b)>=0
    return sum(b)%2==0 and all(
        sum(b[:k]) <= k*(k-1)+sum(min(k,v) for v in b[k:])
        for k in range(1,len(b)+1))


def check_insertion_family(s):
    old = [(1,2),(2,4),(0,3),(0,4)] + [(0,j) for j in range(5,5+s)]
    assert sorted(b-a for a,b in old)==list(range(1,5+s))
    target = old+[(2,5+s)]
    for gap in range(6+s):
        seed = [i+(i>=gap) for i in range(5+s)] + [gap]
        degrees = degree_vector(6+s,[(seed[u],seed[v]) for u,v in target])
        assert not graphical(predicted_prefix_degrees(degrees))
    seed = [i+(i>=3) for i in range(5+s)] + [3]
    swap = {1:2,2:1,4:5,5:4}
    row = [swap.get(a,a) for a in seed]
    assert sorted(abs(row[u]-row[v]) for u,v in target)==list(range(1,6+s))


def verify():
    expected = (3,1,3,1,1,3,1,1,2)
    matches = []
    unit_slide_example = []
    for m in range(1,9):
        ranked = set()
        tree_ranked = set()
        trials = 0
        for starts in product(*(range(m+1-d) for d in range(1,m+1))):
            trials += 1
            edges = boundary(starts)
            deg = degree_vector(m+1,edges)
            assert predicted_prefix_degrees(deg) == degree_vector(m,prefix_graph(starts))
            if min(deg) > 0:
                ranked.add(deg)
                if connected(m+1,edges):
                    tree_ranked.add(deg)
            if deg == expected:
                matches.append(starts)
                assert not connected(m+1,edges)
            if deg == (2,1,2,1,2):
                unit_slide_example.append(starts)
        assert trials == factorial(m)
        if m<8:
            assert ranked == tree_ranked
        else:
            assert len(ranked-tree_ranked) == 6
            assert len(ranked) == 1213 and len(tree_ranked) == 1207
    assert matches == [(2,4,2,1,0,2,0,0),(4,1,2,2,0,2,0,0)]
    assert unit_slide_example == [(1,2,0,0),(2,0,1,0)]
    assert predicted_prefix_degrees(expected) == (5,5,3,3,3,1,1,1)
    for s in range(65):
        check_insertion_family(s)
    print("Verified all boundary rows through 8 edges. At 8 edges, 1207 of 1213 positive degree profiles have tree realizations.")
    print("Both boundary rows of the displayed degree profile are disconnected.")
    print("Checked every insertion gap and the two-swap correction for padding sizes 0 through 64.")


if __name__ == "__main__":
    verify()

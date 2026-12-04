
"""
Execution:    python -m algs4.bag ../dataset/tobe.txt

% more ../dataset/tobe.txt
to be or not to - be - - that - - - is

% python -m algs4.bag ../dataset/tobe.txt
to be or not to - be - - that - - - is
"""

from algs4.utils.linklist import Node, LinkIterator


class Bag:

    def __init__(self):
        self.first = None
        self.n = 0

    def __str__(self):
        return " ".join(str(i) for i in self)

    def __iter__(self):
        return LinkIterator(self.first)

    def size(self):
        return self.n

    def is_empty(self):
        return self.first is None

    def add(self, item):
        oldfirst = self.first
        self.first = Node(item, oldfirst)
        self.n += 1


if __name__ == '__main__':
    import sys
    for line in sys.stdin:
        bag = Bag()
        for item in line.split():
            bag.add(item)
        print("size of bag = ", bag.size())
        for i in bag:
            print(i)
class Edge:
    def __init__(self, v, w, weight):
        self.v = v
        self.w = w
        self.weight = weight

    def __str__(self):
        return "%d-%s %.5f" % (self.v, self.w, self.weight)

    def __lt__(self, other):
        return self.weight < other.weight

    def __gt__(self, other):
        return self.weight > other.weight

    def either(self):
        return self.v

    def other(self, v):
        if v == self.v:
            return self.w
        elif v == self.w:
            return self.v
        else:
            raise Exception("invalid edge")
"""
 *  Execution:    python -m algs4.edge_weighted_graph filename.txt
 *  Data files:   ../dataset/tinyEWG.txt
 *                ../dataset/mediumEWG.txt
 *                ../dataset/largeEWG.txt
 *
 *  An edge-weighted undirected graph, implemented using adjacency lists.
 *  Parallel edges and self-loops are permitted.
 *
 *  % python -m algs4.edge_weighted_graph ../dataset/tinyEWG.txt
 *  8 16
 *  0: 6-0 0.58000  0-2 0.26000  0-4 0.38000  0-7 0.16000
 *  1: 1-3 0.29000  1-2 0.36000  1-7 0.19000  1-5 0.32000
 *  2: 6-2 0.40000  2-7 0.34000  1-2 0.36000  0-2 0.26000  2-3 0.17000
 *  3: 3-6 0.52000  1-3 0.29000  2-3 0.17000
 *  4: 6-4 0.93000  0-4 0.38000  4-7 0.37000  4-5 0.35000
 *  5: 1-5 0.32000  5-7 0.28000  4-5 0.35000
 *  6: 6-4 0.93000  6-0 0.58000  3-6 0.52000  6-2 0.40000
 *  7: 2-7 0.34000  1-7 0.19000  0-7 0.16000  5-7 0.28000  4-7 0.37000
 *
"""
from algs4.bag import Bag
from algs4.edge import Edge


class EdgeWeightedGraph:
    def __init__(self, v=0, **kwargs):
        self.V = v
        self.E = 0
        self.adj = [Bag() for _ in range(self.V)]

        if 'file' in kwargs:
            # init a digraph by a file input
            in_file = kwargs['file']
            self.V = int(in_file.readline())
            self.adj = [Bag() for _ in range(self.V)]
            E = int(in_file.readline())
            for i in range(E):
                v, w, weight = in_file.readline().split()
                self.add_edge(Edge(int(v), int(w), float(weight)))

    def __str__(self):
        s = "%d vertices, %d edges\n" % (self.V, self.E)
        for i in range(self.V):
            adjs = " ".join([str(x) for x in self.adj[i]])
            s += "%d: %s\n" % (i, adjs)
        return s

    def add_edge(self, e):
        v = e.either()
        w = e.other(v)
        self.adj[v].add(e)
        self.adj[w].add(e)
        self.E += 1

    def edges(self):
        edges = []
        for v in range(self.V):
            for e in self.adj[v]:
                if e.other(v) > v:
                    edges.append(e)
        return edges


if __name__ == "__main__":
    import sys
    graph = EdgeWeightedGraph(file=open(sys.argv[1]))
    print(graph)
class IndexMinPQ:
    """Indexed min-priority queue used by the reference PrimMST."""

    def __init__(self, n):
        if n < 0:
            raise ValueError("capacity must be non-negative")
        self.pq = []
        self.qp = [-1] * n
        self.keys = [None] * n

    def _validate_index(self, index):
        if index < 0 or index >= len(self.qp):
            raise IndexError("index is outside the priority queue capacity")

    def _exchange(self, i, j):
        self.pq[i], self.pq[j] = self.pq[j], self.pq[i]
        self.qp[self.pq[i]] = i
        self.qp[self.pq[j]] = j

    def insert(self, i, item):
        self._validate_index(i)
        if self.contains(i):
            raise ValueError("index is already in the priority queue")
        self.keys[i] = item
        self.qp[i] = len(self.pq)
        self.pq.append(i)
        self.swim(self.qp[i])

    def change(self, i, item):
        self._validate_index(i)
        if not self.contains(i):
            raise ValueError("index is not in the priority queue")
        self.keys[i] = item
        self.swim(self.qp[i])
        self.sink(self.qp[i])

    def contains(self, index):
        self._validate_index(index)
        return self.qp[index] != -1

    def delete(self, i):
        self._validate_index(i)
        if not self.contains(i):
            raise ValueError("index is not in the priority queue")
        position = self.qp[i]
        self._exchange(position, len(self.pq) - 1)
        self.pq.pop()
        self.qp[i] = -1
        self.keys[i] = None
        if position < len(self.pq):
            moved_index = self.pq[position]
            self.swim(position)
            self.sink(self.qp[moved_index])
        return i

    def decrease_key(self, i, key):
        self._validate_index(i)
        if not self.contains(i):
            raise ValueError("index is not in the priority queue")
        if self.keys[i] <= key:
            raise ValueError("new key must be strictly smaller")
        self.keys[i] = key
        self.swim(self.qp[i])

    def greater(self, i, j):
        return self.keys[self.pq[i]] > self.keys[self.pq[j]]

    def min(self):
        if self.is_empty():
            raise IndexError("priority queue is empty")
        return self.keys[self.pq[0]]

    def del_min(self):
        if self.is_empty():
            raise IndexError("priority queue is empty")
        minimum = self.pq[0]
        self._exchange(0, len(self.pq) - 1)
        self.pq.pop()
        self.qp[minimum] = -1
        self.keys[minimum] = None
        if self.pq:
            self.sink(0)
        return minimum

    def is_empty(self):
        return not self.pq

    def size(self):
        return len(self.pq)

    def swim(self, k):
        while k > 0:
            parent = (k - 1) // 2
            if not self.greater(parent, k):
                break
            self._exchange(parent, k)
            k = parent

    def sink(self, k):
        size = len(self.pq)
        while 2 * k + 1 < size:
            child = 2 * k + 1
            if child + 1 < size and self.greater(child, child + 1):
                child += 1
            if not self.greater(k, child):
                break
            self._exchange(k, child)
            k = child

"""
 *  Execution:    python -m algs4.prim_mst filename.txt
 *  Data files:   ../dataset/tinyEWG.txt
 *                ../dataset/mediumEWG.txt
 *                ../dataset/largeEWG.txt
 *
 *  Compute a minimum spanning forest using a lazy version of Prim's
 *  algorithm.
 *
 *  %  python -m algs4.prim_mst ../dataset/tinyEWG.txt
 *  0-7 0.16000
 *  1-7 0.19000
 *  0-2 0.26000
 *  2-3 0.17000
 *  5-7 0.28000
 *  4-5 0.35000
 *  6-2 0.40000
 *  1.81000
 *
 *  % python -m algs4.prim_mst ../dataset/mediumEWG.txt
 *  0-225   0.02383
 *  49-225  0.03314
 *  44-49   0.02107
 *  44-204  0.01774
 *  49-97   0.03121
 *  202-204 0.04207
 *  176-202 0.04299
 *  176-191 0.02089
 *  68-176  0.04396
 *  58-68   0.04795
 *  10.46351
 *
 *  % python -m algs4.prim_mst ../dataset/largeEWG.txt
 *  ...
 *  647.66307
 *
"""

from algs4.edge_weighted_graph import EdgeWeightedGraph
from algs4.index_min_pq import IndexMinPQ


class PrimMST:
    def __init__(self, g):
        self.edgeTo = [None for _ in range(g.V)]
        self.distTo = [float("inf") for _ in range(g.V)]
        self.marked = [False for _ in range(g.V)]
        self.pq = IndexMinPQ(g.V)

        for v in range(g.V):
            if not self.marked[v]:
                self.prim(g, v)

    def prim(self, g, s):
        self.distTo[s] = 0
        self.pq.insert(s, self.distTo[s])
        while not self.pq.is_empty():
            v = self.pq.del_min()
            self.visit(g, v)

    def visit(self, g, v):
        self.marked[v] = True
        for e in g.adj[v]:
            w = e.other(v)
            if self.marked[w]:
                continue
            if e.weight < self.distTo[w]:
                self.distTo[w] = e.weight
                self.edgeTo[w] = e
                if self.pq.contains(w):
                    self.pq.decrease_key(w, self.distTo[w])
                else:
                    self.pq.insert(w, self.distTo[w])

    def edges(self):
        return [e for e in self.edgeTo if e != None]

    def weight(self):
        return sum([e.weight for e in self.edges()])


if __name__ == "__main__":
    import sys
    g = EdgeWeightedGraph(file=open(sys.argv[1]))
    mst = PrimMST(g)
    for e in mst.edges():
        print(e)
    print("%.5f" % mst.weight())

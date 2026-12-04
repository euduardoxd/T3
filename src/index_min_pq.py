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

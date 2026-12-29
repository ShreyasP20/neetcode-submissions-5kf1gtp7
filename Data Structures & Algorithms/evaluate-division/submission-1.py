from typing import List


class UnionFind:

    def __init__(self):
        self.parent = {}
        self.weight = {}
        self.size = {}

    def add(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.weight[x] = 1.0
            self.size[x] = 1

    def find(self, x):
        if self.parent[x] != x:
            original_parent = self.parent[x]

            self.parent[x] = self.find(original_parent)

            self.weight[x] *= self.weight[original_parent]

        return self.parent[x]

    def union(self, a, b, value):
        self.add(a)
        self.add(b)

        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return

        if self.size[root_a] > self.size[root_b]:
            self.parent[root_b] = root_a

            self.weight[root_b] = (
                self.weight[a] / (value * self.weight[b])
            )

            self.size[root_a] += self.size[root_b]

        else:
            self.parent[root_a] = root_b

            self.weight[root_a] = (
                value * self.weight[b] / self.weight[a]
            )

            self.size[root_b] += self.size[root_a]

    def query(self, a, b):
        if a not in self.parent or b not in self.parent:
            return -1.0

        if self.find(a) != self.find(b):
            return -1.0

        return self.weight[a] / self.weight[b]


class Solution:

    def calcEquation(
        self,
        equations: List[List[str]],
        values: List[float],
        queries: List[List[str]]
    ) -> List[float]:

        union_find = UnionFind()
        result = []

        for (a, b), value in zip(equations, values):
            union_find.union(a, b, value)

        for source, target in queries:
            result.append(union_find.query(source, target))

        return result
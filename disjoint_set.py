class DisjointSets:
    def __init__(self):
        self.parent = {}
        self.rank = {}

    def make_set(self, fish_id):
        """Creates a new isolated fish (a school of its own)."""
        self.parent[fish_id] = fish_id
        self.rank[fish_id] = 0

    def find(self, fish_id):
        """Finds the leader (root representative) of the fish's school."""
        if self.parent[fish_id] != fish_id:
            self.parent[fish_id] = self.find(self.parent[fish_id])
        return self.parent[fish_id]

    def union(self, fish_a, fish_b):
        """Merges two different fish schools into one."""
        root_a = self.find(fish_a)
        root_b = self.find(fish_b)

        if root_a != root_b:
            if self.rank[root_a] > self.rank[root_b]:
                self.parent[root_b] = root_a
            elif self.rank[root_a] < self.rank[root_b]:
                self.parent[root_a] = root_b
            else:
                self.parent[root_b] = root_a
                self.rank[root_a] += 1
            return True
        return False
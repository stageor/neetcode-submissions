class Solution(object):
    def findRedundantConnection(self, edges):
        node_count = len(edges)

        # at the start every node is its own group leader
        self.group_leader_of = []
        for node in range(node_count + 1):
            self.group_leader_of.append(node)

        for edge in edges:
            node_a = edge[0]
            node_b = edge[1]
            leader_a = self.find_leader(node_a)
            leader_b = self.find_leader(node_b)

            # already in the same group: this edge closes a loop
            already_connected = (leader_a == leader_b)
            if already_connected:
                return edge

            # merge the two groups into one
            self.group_leader_of[leader_b] = leader_a

        return []

    def find_leader(self, node):
        while self.group_leader_of[node] != node:
            # shortcut: point to grandparent, so later searches are shorter
            self.group_leader_of[node] = self.group_leader_of[self.group_leader_of[node]]
            node = self.group_leader_of[node]
        return node
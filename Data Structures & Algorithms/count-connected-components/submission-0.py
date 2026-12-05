class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        edge_map = {i:[] for i in range(n)}
        for edge in edges:
            a = edge[0]
            b = edge[1]
            edge_map[a].append(b)
            edge_map[b].append(a)
        ans = 0
        visited = set()
        for node in range(n):
            if node not in visited:
                ans += 1
                self.isConnected(node, edge_map, visited)
        return ans

    def isConnected(self, node, edge_map, visited):
        if edge_map[node]:
            visited.add(node)
            for neighbor in edge_map[node]:
                if neighbor not in visited:
                    self.isConnected(neighbor, edge_map, visited)
                
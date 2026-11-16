class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # Valid Tree means no cycle and fully connected
        edge_map = {i:[] for i in range(n)}
        for n1,n2 in edges:
            edge_map[n1].append(n2)
            edge_map[n2].append(n1)
        print(edge_map)
        visited = set()
        result = self.has_cycles(0, edge_map, visited, -1)
        if result:
            print(result)
            return False
        else:
            print(visited)
            return len(visited) == n


    def has_cycles(self, node, edge_map, visited, parent):
        if node in visited:
            return True      
        visited.add(node)
        for n in edge_map[node]:
            if n != parent:
                res = self.has_cycles(n, edge_map, visited, node)
                if res:
                    return True
        return False

class Node:
    def __init__(self,val,neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors else []

class Graph:
    def __init__(self):
        self.node_map = {}
    
    def add(self, key, value):
        self.node_map[key] = value


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        my_graph = Graph()
        for i in range(numCourses):
            node = Node(i)
            my_graph.add(i,node)
        
        for course, prereq in prerequisites:
            my_graph.node_map[prereq].neighbors.append(my_graph.node_map[course])

        visited = set()
        for node in my_graph.node_map.values():
            if node not in visited:
                if self.check_cycle(node, set(), visited):
                    return False
        
        return True
    
    def check_cycle(self, node, visited, master_visited):
        if node in visited:
            return True
        elif node in master_visited:
            return False
        else:
            visited.add(node)
            master_visited.add(node)
            res = False
            for n in node.neighbors:
                res |= self.check_cycle(n, visited, master_visited)
                if res:
                    return True
            visited.remove(node)
            return res



        
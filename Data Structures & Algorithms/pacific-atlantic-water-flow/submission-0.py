class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ans = []
        num_rows = len(heights)
        num_cols = len(heights[0])
        reach_pacific = set()
        
        for c in range(num_cols):
            visited = self.explore(num_rows, num_cols, set(), 0, c, heights)
            reach_pacific.update(visited)

        for r in range(num_rows):
            visited = self.explore(num_rows, num_cols, set(), r, 0, heights)
            reach_pacific.update(visited)
        
        reach_atlantic = set()
        for c in range(num_cols):
            visited = self.explore(num_rows, num_cols, set(), num_rows-1, c, heights)
            reach_atlantic.update(visited)

        for r in range(num_rows):
            visited = self.explore(num_rows, num_cols, set(), r, num_cols-1, heights)
            reach_atlantic.update(visited)
        common = reach_atlantic.intersection(reach_pacific)
        ans = []
        for element in common:
            ans.append([element[0],element[1]])
        return ans

    
    def explore(self, num_rows, num_cols, visited, r, c, heights):
        visited.add((r,c))
        # Go up
        up_r = r - 1
        up_c = c
        if up_r >= 0 and (up_r,up_c) not in visited and heights[r][c]<=heights[up_r][up_c]:
            self.explore(num_rows, num_cols, visited, up_r, up_c, heights)

        # Go down
        down_r = r + 1
        down_c = c
        if down_r < num_rows and (down_r,down_c) not in visited and heights[r][c]<=heights[down_r][down_c]:
            self.explore(num_rows, num_cols, visited, down_r, down_c, heights)

        # Go left
        left_r = r
        left_c = c - 1
        if left_c >= 0 and (left_r,left_c) not in visited and heights[r][c]<=heights[left_r][left_c]:
            self.explore(num_rows, num_cols, visited, left_r, left_c, heights)

        # Go right
        right_r = r
        right_c = c + 1
        if right_c < num_cols and (right_r,right_c) not in visited and heights[r][c]<=heights[right_r][right_c]:
            self.explore(num_rows, num_cols, visited, right_r, right_c, heights)
        
        return visited


         
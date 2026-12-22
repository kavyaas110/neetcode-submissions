class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj_list = {c:set() for word in words for c in word}

        for i in range(len(words)-1):
            w1, w2 = words[i], words[i+1]
            w1_len = len(w1)
            w2_len = len(w2)
            minLen = min(w1_len,w2_len)

            if w2_len < w1_len and w1[:minLen] == w2[:minLen]:
                return ""
            
            for j in range(minLen):
                if w1[j] != w2[j]:
                    adj_list[w1[j]].add(w2[j])
                    break
        
        visit = {} # False = visited, True = current path
        res = []

        def dfs(c):
            if c in visit:
                return visit[c]
            
            visit[c] = True
            for n in adj_list[c]:
                if dfs(n):
                    return True
            visit[c] = False
            res.append(c)

        for n in adj_list:
            if dfs(n):
                return ""
        
        res.reverse()
        return "".join(res)

            

        
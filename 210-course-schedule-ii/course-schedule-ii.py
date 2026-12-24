class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        # topological sort requires indegrees and adj neighbors
        # start with indegree = 0 vertices first and only append if indegree == 0
        # works because all arrows/indegree will vanish and be added to res list in order
        
        # setup indegree dict and adj dict
        ind = {v:0 for v in range(numCourses)}
        adj = defaultdict(list)

        for a,b in prerequisites:
            adj[b].append(a)
            ind[a] += 1
        
        # topolocial sort starting w/ quque with ind = 0
        res = []
        q = deque([v for v in ind if ind[v] == 0])

        while q:
            node = q.popleft()
            res.append(node)

            for nei in adj[node]: # procesing each neighbor
                ind[nei] -= 1 # remove the link to nodes neighbor
                if ind[nei] == 0:
                    q.append(nei)

        return res if len(res) == numCourses else []
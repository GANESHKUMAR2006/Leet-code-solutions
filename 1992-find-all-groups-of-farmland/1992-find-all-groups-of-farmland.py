class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ans = []
        n = len(land)
        m = len(land[0])
        direction = [(1,0),(-1,0),(0,1),(0,-1)]
        visit = [[False]*(m) for _ in range(n)]

        def dfs(i,j):
            self.s1 = max(i,self.s1)
            self.s2 = max(j,self.s2)
            if i<0 or i>=n or j<0 or j>=m:
                return 
            for nr,nc in direction:
                r,c=i+nr,j+nc 
                if 0<=r<n and 0<=c<m and land[r][c]==1 and not visit[r][c]:
                    visit[r][c]=True
                    dfs(r,c)
            
            

        for i in range(n):
            for j in range(m):
                if land[i][j]==1 and not visit[i][j]:
                    left = i 
                    right = j 
                    self.s1 = i 
                    self.s2 = j
                    visit[i][j] = True 
                    dfs(i,j)
                    ans.append([left,right,self.s1,self.s2])
                    
                    
        return ans
from collections import deque


class Solution:
         
    def helper(self,adj,visited,start):
        
        answer=[]
        l=len(adj)
        
        answer.append(start)
        q=deque()
        
        
        q.append(start)
        
        visited[start]=True
        
        while(len(q)>=1):
            
            neighbour=q.popleft()
                        
            for neigh in adj[neighbour]:
                
                
                if visited[neigh]!=True:
                
                    answer.append(neigh)
                    
                    visited[neigh]=True
                    
                    q.append(neigh)
                    
        return answer
                
                
                
    
    
    def bfs(self, adj):
        
        n=len(adj)
        visited=[False]*n
        
        finalanswer=self.helper(adj,visited,0)
        
        return finalanswer

        
        
        
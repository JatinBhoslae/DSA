from collections import deque

def bfs(start, adj):
    visited = {node: 0 for node in adj} 
    visited[start] = 1
    queue = deque()
    
    queue.append(start)
    
    while queue:
        node = queue.popleft()
        print(node , end = "->")
        
        for neighbor in adj[node]:
            if  not visited[neighbor]:
                queue.append(neighbor)
                visited[neighbor] = 1
adj = {
    "Home" : ["Stionary","Bus_Stop"],
    "Stionary" : ["Home","Railway_Stn"],
    "Bus_Stop" : ["Home","College"],
    "Railway_Stn" : ["Stionary"],
    "College" : ["Bus_Stop"]
}

bfs("Home", adj)
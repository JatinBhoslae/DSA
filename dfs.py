def dfs(start, adj):
    visited = {node: 0 for node in adj} 
    stack = []
    stack.append(start)
    visited[start] = 1
    
    while stack :
        node = stack.pop()
        print(node , end = "->")
            
        for neighbor in reversed(adj[node]):
            if not visited[neighbor]:
                stack.append(neighbor)
                visited[neighbor] = 1
adj = {
    "Home" : ["Stionary","Bus_Stop"],
    "Stionary" : ["Home","Railway_Stn"],
    "Bus_Stop" : ["Home","College"],
    "Railway_Stn" : ["Stionary"],
    "College" : ["Bus_Stop"]
}
dfs("Home", adj)

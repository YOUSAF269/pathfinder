from algorithms import bfs, dijkstra, path_cost
grid=[[0]*3 for _ in range(3)]
b=bfs(grid,(0,0),(2,2))
d=dijkstra(grid,(0,0),(2,2))
print(len(b["path"]),path_cost(grid,b["path"]))
print(len(d["path"]),path_cost(grid,d["path"]))
grid=[[0,0,0],[0,2,0],[0,0,0]]
b=bfs(grid,(1,0),(1,2))
d=dijkstra(grid,(1,0),(1,2))
print(len(b["path"]),path_cost(grid,b["path"]))
print(len(d["path"]),path_cost(grid,d["path"]))
grid=[[0,1,0],[1,0,0],[0,0,0]]
print(dijkstra(grid,(0,0),(2,2))["path"])
grid=[[0]*3 for _ in range(3)]
d=dijkstra(grid,(0,0),(0,0))
print(d["path"],path_cost(grid,d["path"]))
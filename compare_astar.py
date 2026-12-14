from algorithms import dijkstra,astar,manhattan,path_cost
print(manhattan((0,0),(2,3)),manhattan((1,1),(1,1)))
grid=[[0]*3 for _ in range(3)]
a=astar(grid,(0,0),(2,2))
print(len(a["path"]),path_cost(grid,a["path"]))
grid=[[0,0,0],[0,2,0],[0,0,0]]
a=astar(grid,(1,0),(1,2))
d=dijkstra(grid,(1,0),(1,2))
print(len(a["path"]),path_cost(grid,a["path"]))
print(path_cost(grid,a["path"])==path_cost(grid,d["path"]))
grid=[[0,1,0],[1,0,0],[0,0,0]]
print(astar(grid,(0,0),(2,2))["path"])
grid=[[0]*3 for _ in range(3)]
a=astar(grid,(0,0),(0,0))
print(a["path"],path_cost(grid,a["path"]))
grid=[[0]*10 for _ in range(10)]
a=astar(grid,(0,0),(0,9))
d=dijkstra(grid,(0,0),(0,9))
print(len(d["order"]),len(a["order"]))
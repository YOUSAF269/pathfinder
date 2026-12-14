#dict
dist={"a":5}
if "a" not in dist or 3<dist["a"]:
    dist["a"]=3
if "b" not in dist or 4<dist["b"]:
    dist["b"]=4
print(dist)
#continue
for n in range(1,6):
    if n%2==0:
        continue
    print(n)
#exercises
grid=[[0,2],[0,0]]
print(grid[0][1]==2)
dist={"a":5}
if "a" not in dist or 7<dist["a"]:
    dist["a"]=7
if "c" not in dist or 2<dist["c"]:
    dist["c"]=2
print(dist)
for i in range(11):
    if i%3!=0:
        print(i)
#buildtask
import heapq
from algorithms import get_neighbors
def cell_cost(grid,cell):
    r,c=cell
    if grid[r][c]==2:
        return 5
    else:
        return 1
def dijkstra_costs(grid,start):
    dist={start:0}
    heap=[(0,start)]
    while heap:
        cost,cell=heapq.heappop(heap)
        if cost>dist[cell]:
            continue
        for neighbor in get_neighbors(grid,cell):
            new_cost=cost+cell_cost(grid,neighbor)
            if neighbor not in dist or new_cost<dist[neighbor]:
                dist[neighbor]=new_cost
                heapq.heappush(heap,(new_cost,neighbor))
    return dist
grid=[[0]*3 for _ in range(3)]
dist=dijkstra_costs(grid,(0, 0))
print(dist[(2,2)])# 4
print(len(dist))# 9
grid=[[0,0,0],[0,2,0],[0,0,0]]
dist=dijkstra_costs(grid,(0, 0))
print(dist[(1,1)])# 6
print(dist[(2,2)])# 4(going around the mud is cheaper)
grid=[[0,2,0],[0,2,0],[0,2,0]]
dist=dijkstra_costs(grid,(0, 0))
print(dist[(0,1)])# 5
print(dist[(0,2)])# 6
print(dist[(2,2)])# 8
grid=[[0,1,0],[1,0,0],[0,0,0]]
print(dijkstra_costs(grid,(0,0)))# {(0,0):0}

"""def double(x):
    return x*2
def test_double():
    assert double(4)==8
def test_double_zero():
    assert double(0)==0
def test_double_negative():
    assert double(-3)==-6
def add_one(x):
    return x+1
def add_two(x):
    return x+2
for f in [add_one,add_two]:
    print(f(10))
"""
from algorithms import bfs,dijkstra,astar,path_cost,manhattan
def empty_grid(n):
    return [[0]*n for _ in range(n)]
def test_bfs_empty_grid():
    grid=empty_grid(5)
    result=bfs(grid,(0,0),(4,4))
    assert len(result["path"])==9
    assert result["path"][0]==(0,0)
    assert result["path"][-1]==(4,4)
def test_start_equals_goal():
    grid=empty_grid(3)
    for algo in [bfs,dijkstra,astar]:
        result=algo(grid,(0,0),(0,0))
        assert result["path"]==[(0,0)]
def test_no_path():
    grid=empty_grid(5)
    for r in range(5):
        grid[r][2]=1
    for algo in [bfs,dijkstra,astar]:
        result=algo(grid,(0,0),(0,4))
        assert result["path"]==[]
def test_dijkstras_and_astar_same_cost():
    grid=[[0,0,0],[0,2,0],[0,0,0]]
    d=dijkstra(grid,(1,0),(1,2))
    a=astar(grid,(1,0),(1,2))
    assert path_cost(grid,d["path"])==path_cost(grid,a["path"])
    assert path_cost(grid,a["path"])==4
def test_astar_explores_fewer_cells():
    grid=empty_grid(10)
    d=dijkstra(grid,(0,0),(0,9))
    a=astar(grid,(0,0),(0,9))
    assert len(a["order"])<len(d["order"])
def test_manhattan():
    assert manhattan((0,0),(2,3))==5
    assert manhattan((1,1),(1,1))==0
    assert manhattan((2,3),(0,0))==manhattan((0,0),(2,3))

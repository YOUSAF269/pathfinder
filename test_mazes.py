import random
from algorithms import bfs,dijkstra,astar,path_cost
from mazes import random_grid
def test_shape():
    grid=random_grid(6,8,0.3)
    assert len(grid)==6
    assert len(grid[0])==8
def test_no_walls():
    grid=random_grid(5,5,0)
    for row in grid:
        assert row.count(0)==5
def test_all_walls_except_corners():
    grid=random_grid(5,5,1)
    walls=0
    for row in grid:
        walls+=row.count(1)
    assert walls==23
    assert grid[0][0]==0
    assert grid[4][4]==0
def test_algorithms_agree_on_100_random_grids():
    for seed in range(100):
        random.seed(seed)
        grid=random_grid(10,10,0.25,0.15)
        b=bfs(grid,(0,0),(9,9))
        d=dijkstra(grid,(0,0),(9,9))
        a=astar(grid,(0,0),(9,9))
        # TODO 3
        assert (b["path"]==[])==(d["path"]==[])
        assert (d["path"]==[])==(a["path"]==[])
        # TODO 4
        assert path_cost(grid,d["path"])==path_cost(grid,a["path"])
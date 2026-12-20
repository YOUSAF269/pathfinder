from algorithms import bfs
def is_valid_path(grid,path):
  for i in range(len(path)):
    r,c=path[i]
    assert grid[r][c]!=1,"path grows through a wall"
    if i>0:
      pr,pc=path[i-1]
      assert abs(r-pr)+abs(c-pc)==1,"path jumps cells"
  return True
# Grid A:empty5x5
grid=[[0]*5 for _ in range(5)]
result=bfs(grid,(0,0),(4,4))
assert len(result["path"])==9
assert result["path"][0]==(0, 0)
assert result["path"][-1]==(4, 4)
assert is_valid_path(grid,result["path"])
# Grid B:wall with a gap at the bottom
grid=[[0]*5 for _ in range(5)]
for r in range(4):
    grid[r][2]=1
result=bfs(grid,(0, 0),(0, 4))
assert len(result["path"])==13
assert is_valid_path(grid,result["path"])
# Grid C:wall with no gap
grid=[[0]*5 for _ in range(5)]
for r in range(5):
    grid[r][2]=1
result=bfs(grid,(0, 0),(0, 4))
assert result["path"]==[]
# Edge case 1:start equals goal
grid=[[0]*5 for _ in range(5)]
result=bfs(grid,(0, 0),(0, 0))
assert result["path"]==[(0, 0)]
# Edge case 2:goal is a wall
grid[4][4]=1
result=bfs(grid, (0, 0), (4, 4))
assert result["path"]==[]
print("All tests passed!")
      

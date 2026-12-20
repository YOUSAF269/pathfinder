"""import random
print(random.random())
x=random.random()
print(x<0.3)
random.seed(5)
print(random.random())
random.seed(5)
print(random.random())
def greet(name,times=1):
    for i in range(times):
        print("hi",name)
greet("sai")
greet("sai",3)
x=0.35
if x<0.3:
    print("wall")
elif x<0.5:
    print("mud")
else:
    print("floor")
row=[0,1,0,0,1]
print(row.count(1))
print(random.random())
print(random.random())
print(random.random())"""
import random
def random_grid(rows,cols,wall_chance,mud_chance=0):
    grid=[]
    for r in range(rows):
        row=[]
        for c in range(cols):
            x=random.random()
            if x<wall_chance:
                row.append(1)
            elif x<wall_chance+mud_chance:
                row.append(2)
            else:
                row.append(0)
        grid.append(row)
    grid[0][0]=0
    grid[rows-1][cols-1]=0
    return grid
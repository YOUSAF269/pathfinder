#heap basics
import heapq
from collections import deque
heap=[]
heapq.heappush(heap,5)
heapq.heappush(heap,1)
heapq.heappush(heap,3)
heapq.heappush(heap,4)
print(heapq.heappop(heap))
print(heapq.heappop(heap))
print(heapq.heappop(heap))
print(heapq.heappop(heap))
#tuples and items
heap1=[]
heapq.heappush(heap,(5,(0,1)))
heapq.heappush(heap,(1,(1,0)))
heapq.heappush(heap,(3,(2,2)))
cost,cell=heapq.heappop(heap)
print(cost,cell)
#queue vs heap
q=deque([5,1,3])
print(q.popleft())
h=[5,1,3]
heapq.heapify(h)
print(heapq.heappop(h))
#exercises
l=[]
heapq.heappush(l,8)
heapq.heappush(l,2)
heapq.heappush(l,6)
heapq.heappush(l,4)
while l:
    print(heapq.heappop(l))
l1=[]
heapq.heappush(l1,(3,"c"))
heapq.heappush(l1,(2,"a"))
heapq.heappush(l1,(2,"b"))
while l1:
    print(heapq.heappop(l1))
#build task
def sorted_by_cost(items):
    heap3=[]
    for cell,cost in items:
        heapq.heappush(heap3,(cost,cell))
    result=[]
    while heap3:
        cost,cell=heapq.heappop(heap3)
        result.append((cell,cost))
    return result
items=[((0,1),5),((1,0),1),((2,2),3)]
print(sorted_by_cost(items))
print(sorted_by_cost([((0,1),2),((0,0),2)]))
print(sorted_by_cost([]))




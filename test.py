from stack import Stack
from queue import Queue

stack = Stack()
print("Stack Test:")
for i in range(1, 6):
    stack.push(i)  # 1,2,3,4,5

for _ in range(3):
    print("Popped:", stack.pop())

print("Peek:", stack.peek())   
print("Size:", stack.size())   

queue = Queue()
print("\nQueue Test:")
for i in range(1, 6):
    queue.enqueue(i) 
for _ in range(2):
    print("Dequeued:", queue.dequeue())

print("Front:", queue.front())  
print("Size:", queue.size())    
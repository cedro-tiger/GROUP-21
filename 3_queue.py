class Queue:
 def __init__(s): s.a=[]
 def enqueue(s,x): s.a.append(x)
 def dequeue(s): return s.a.pop(0)
 def peek(s): return s.a[0]
q=Queue()
for i in [1,2,3]:
 q.enqueue(i);print(q.a)
q.dequeue();print(q.a)

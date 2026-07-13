from collections import deque
class T:
 def __init__(s,v):s.v=v;s.l=s.r=None
def ins(r,v):
 if not r:return T(v)
 if v<r.v:r.l=ins(r.l,v)
 else:r.r=ins(r.r,v)
 return r
r=None
for v in [4,2,6,1,3,5,7]:r=ins(r,v)
q=deque([r])
while q:
 n=q.popleft();print(n.v,end=" ")
 if n.l:q.append(n.l)
 if n.r:q.append(n.r)
print()
def ino(n):
 if n:ino(n.l);print(n.v,end=" ");ino(n.r)
ino(r)

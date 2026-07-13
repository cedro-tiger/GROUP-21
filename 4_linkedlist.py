class N:
 def __init__(s,v): s.v=v;s.n=None
class L:
 def __init__(s): s.h=None
 def head(s,v): n=N(v);n.n=s.h;s.h=n
 def tail(s,v):
  n=N(v)
  if not s.h: s.h=n; return
  c=s.h
  while c.n:c=c.n
  c.n=n
 def delete(s,v):
  c=s.h;p=None
  while c:
   if c.v==v:
    if p:p.n=c.n
    else:s.h=c.n
    return
   p,c=c,c.n
 def show(s):
  c=s.h
  while c: print(c.v,end=" "); c=c.n
l=L();l.head(2);l.head(1);l.tail(3);l.delete(2);l.show()

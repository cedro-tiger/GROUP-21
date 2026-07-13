class Stack:
 def __init__(s): s.a=[]
 def push(s,x): s.a.append(x)
 def pop(s): return s.a.pop()
 def peek(s): return s.a[-1] if s.a else None
def balanced(e):
 st=Stack();m={')':'(',']':'[','}':'{'}
 for c in e:
  if c in "([{": st.push(c)
  elif c in m:
   if not st.a or st.pop()!=m[c]: return False
 return not st.a
print(balanced("{[()]}"))

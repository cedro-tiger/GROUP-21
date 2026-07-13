a=list(range(1,41,2));t=21
c=0
for x in a:
 c+=1
 if x==t:break
print("Linear",c)
l,r,cmp=0,len(a)-1,0
while l<=r:
 m=(l+r)//2;cmp+=1
 if a[m]==t:break
 elif a[m]<t:l=m+1
 else:r=m-1
print("Binary",cmp)

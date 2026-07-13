a=[5,2,4,1,3]
b=a[:]
for i in range(len(b)-1):
 for j in range(len(b)-1-i):
  if b[j]>b[j+1]:b[j],b[j+1]=b[j+1],b[j]
 print(b)
c=a[:]
for i in range(1,len(c)):
 k=c[i];j=i-1
 while j>=0 and c[j]>k:c[j+1]=c[j];j-=1
 c[j+1]=k
print(c)

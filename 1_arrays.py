# Time: read/update O(1), traverse/max O(n), insert O(n)
arr=[70,80,60,90,75]
print("Before",arr)
print(arr[2]); arr[2]=65
for x in arr: print(x,end=" ")
print("\nMax",max(arr))
arr.append(None)
idx,val=2,85
for i in range(len(arr)-1,idx,-1): arr[i]=arr[i-1]
arr[idx]=val
print("After",arr)

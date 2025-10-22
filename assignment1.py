def bbl_st(arr):

  length=len(arr)
  for i in range(length):
    
    for j in range(0, length-i-1):
      sorted=False
      if arr[j] > arr[j+1] and sorted==False:
        arr[j], arr[j+1] = arr[j+1], arr[j] 
      sorted=True
  
  return arr
def inser_St(arr):
  length=len(arr)
  for i in range(1,length):
    key=arr[i]
    j=i-1
    while j>=0 and key<arr[j]:
     arr[j+1]=arr[j]
     j-=1
    arr[j+1]=key
  return arr
def selection_St(arr):
  length=len(arr)
  for i in range(length):
    min_idx=i
    for j in range(i+1,length):
      if arr[j]<arr[min_idx]:
        min_idx=j
    arr[i],arr[min_idx]=arr[min_idx],arr[i]
  return arr



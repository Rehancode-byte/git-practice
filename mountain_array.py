
def mountain(arr):
    peak=arr[0]
  
    for i in range(1,len(arr)):
        if(arr[i]>peak):
            peak=arr[i]
        else:
            return arr.index(peak)
numbers=[2,3,5,9,10,12,8,7,1]
print(mountain(numbers))

            
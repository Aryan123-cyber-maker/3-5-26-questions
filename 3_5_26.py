def linear_search(arr,target):
    for index in range(len(arr)):
        if arr[index] == target:
            return index
    else:
        return -1
    

A= [1,4,7,8,9,10,12,15]

result = (linear_search,7)
print(result)
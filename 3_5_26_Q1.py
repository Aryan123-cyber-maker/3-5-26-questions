def binaary_search(len,arr):
    mid = (len(arr))//2
    left = 0
    right =  len(arr) -1

    while left <= right:
        mid = (left+right)//2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        
        else:
            right = mid -1
    
    return -1
A= [1,4,7,8,9,10,12,15]

target = (A,7)

print(target)
    



def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    # divide
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    # sorting
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    return merge(left_sorted, right_sorted)


def merge(left, right):
    result = []
    i = j = 0

    # comparing
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1             
        else:
            result.append(right[j])
            j += 1              
    result.extend(left[i:])
    result.extend(right[j:])

    return result




A = [38,27,43,3,9,82]

print(merge_sort(A))
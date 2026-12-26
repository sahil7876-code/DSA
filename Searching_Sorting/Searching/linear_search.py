def linear_search(arr, val):
    for i in range(len(arr)):
        if arr[i] == val:
            return True
        
    return False

arr = [23, 65,10, 2, 56]
val = 101
print(linear_search(arr, val))
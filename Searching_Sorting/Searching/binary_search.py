def binary_search(arr, val):
    n = len(arr)
    low = 0
    cnt =0
    high = len(arr)-1

    while low <= high:
        mid = (low+high)//2
        cnt +=1

        if arr[mid] == val:
            # cnt +=1
            print(cnt)
            return True
        elif arr[mid]< val:
            low = mid + 1
            # cnt +=1
        else:
            high = mid-1
            # cnt +=1
    # print(cnt)
    return False

arr = [1, 10, 32, 45, 56]
val = 10

print(binary_search(arr, val))
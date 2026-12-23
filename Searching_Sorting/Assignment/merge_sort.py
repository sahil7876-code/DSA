def merge(arr, low, mid, high):
    n1 = mid - low + 1
    n2 = high - mid

    left = []
    for i in range(n1):
        left.append(arr[low + i])

    right = []
    for j in range(n2):
        right.append(arr[mid + 1 + j])

    i = 0
    j = 0
    k = low

    while i < n1 and j < n2:
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        k += 1

    while i < n1:
        arr[k] = left[i]
        i += 1
        k += 1

    while j < n2:
        arr[k] = right[j]
        j += 1
        k += 1

def merge_sort(arr, low, high):
    if low < high:
        mid = (low + high) // 2
        merge_sort(arr, low, mid)
        merge_sort(arr, mid + 1, high)
        merge(arr, low, mid, high)

n = int(input("ENter array size:"))
arr = []
for i in range(n):
    ele = int(input("Enter array element"))
    arr.append(ele)
merge_sort(arr, 0, len(arr) - 1)
print(arr)

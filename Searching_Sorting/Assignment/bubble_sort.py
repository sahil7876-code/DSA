def bubble_sort(arr):
    n = len(arr)
    for i in range(n-1):
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def bin_search(arr, target):
    arr = bubble_sort(arr)
    print("Sorted Array", arr)
    low = 0
    high = len(arr) -1

    while low <= high:
        mid = (low+high)//2

        if arr[mid] == target:
            return target,'present in the array'
        elif target > arr[mid]:
            low = mid+1
        else:
            high = mid -1
    return target, 'Not Found'
    # print(arr)


n = int(input("ENter array size:"))
arr = []
for i in range(n):
    ele = int(input("Enter array element"))
    arr.append(ele)

target = int(input("Enter target:"))
print(bin_search(arr, target))
# print(bubble_sort(arr))


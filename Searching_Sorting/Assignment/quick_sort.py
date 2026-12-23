def divide(arr, low, high):
    pivot = arr[low]
    i = low+1
    j = high

    while i <= j:
        while i<= j and arr[i] <= pivot:
            i +=1
        while i <= j and arr[j] > pivot:
            j -= 1
        if i < j:
            arr[i], arr[j] = arr[j], arr[i]

    arr[low], arr[j] = arr[j], arr[low]
    return j

def quick_sort(arr, low, high):
    if low < high:
        d = divide(arr, low, high)
        quick_sort(arr, low, d)
        quick_sort(arr, d+1, high)

n = int(input("ENter array size:"))
arr = []
for i in range(n):
    ele = int(input("Enter array element"))
    arr.append(ele)

quick_sort(arr, 0, len(arr)-1)
print(arr)
def partition(arr, low, high):
    pivot = arr[low]
    i, j = low, high
    while i < j:
        while arr[i] <= pivot and i <= high-1:
            i += 1
        while arr[j] > pivot and j >= low+1:
            j -= 1

        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
    arr[low], arr[j] = arr[j], arr[low]
    return j

def quick_sort(arr, low, high):
    if low < high:
        partition_indx = partition(arr ,low, high)
        quick_sort(arr, low, partition_indx-1)
        quick_sort(arr, partition_indx+1, high)


arr =[4,6,2,5,7,9,1,3]
# arr= ['z','f','h','r','x','s']
quick_sort(arr, 0, len(arr)-1)
print(arr)
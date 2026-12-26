def bubble_sort(ln):
    n = len(ln)
    for i in range(n-1):
        swapped = False
        for j in range(n-i-1):
            if ln[j] > ln[j+1]:
                ln[j], ln[j+1] = ln[j+1], ln[j]
                swapped = True
        if not swapped:
            break
    print(ln)


# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(n - 1, 0, -1):
#         for j in range(i):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#     return arr


n = int(input("enter arry size:"))
ln = []
for i in range(n):
    e = int(input("Enter Array elements"))
    ln.append(e)
bubble_sort(ln)
# print(bubble_sort(ln))
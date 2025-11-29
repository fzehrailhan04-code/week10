def bubbleSort(arr):
    swapped = False
    while swapped:
            for i in range(len(arr) - 1):
                swapped = True
                temp = arr[i+1]
                arr[i+1] = arr[i]
                arr[i] = temp
    for z in range(len(arr)):
        print(arr[z], end=" ❀ ")
    print()
    for z in range(len(arr)):
        print(arr[z], end=" ✿ ")
Arr = [64, 34, 25, 12, 22, 11, 90]

bubbleSort(Arr)
print()


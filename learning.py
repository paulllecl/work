#Searching algorithms
import math


def linear_search(numbers:list[int],query:int):
    for i in range(len(numbers)):
        if numbers[i] == query:
            return i
    return -1

def binary_search(sorted_numbers:list[int],query:int): 
    left = 0
    right = len(sorted_numbers)-1

    while left<=right:
        mid = (left+right)//2

        if sorted_numbers[mid] == query:
            return mid

        elif sorted_numbers[mid]<query:
            left = mid+1

        elif sorted_numbers[mid]>query:
            right = mid-1
            
    return -1


def jump_search(sorted_numbers:list[int],query:int):
    n = len(sorted_numbers)

    if n == 0:
        return -1

    jump = max(1, math.isqrt(n))
    low = 0
    high = jump

    while low<n and sorted_numbers[min(high,n)-1]<query:
        low = high
        high += jump

        if prev >= n:
            return -1

    for i in range(low,min(high,n)):
        if  sorted_numbers[i] == query:
            return i

    return -1


def interpolation_search(sorted_numbers:list[int],query:int):
    low = 0
    high = len(sorted_numbers) - 1

    while low <= high and sorted_numbers[low] <= query <= sorted_numbers[high]:
    
        if sorted_numbers[low] == sorted_numbers[high]:
            return low if sorted_numbers[low] == query else -1

        pos = low + (
            (query - sorted_numbers[low]) * (high - low)
            // (sorted_numbers[high] - sorted_numbers[low])
        )

        if sorted_numbers[pos] == query:
            return pos

        elif sorted_numbers[pos] < query:
            low = pos + 1

        else:
            high = pos - 1

    return -1


#Sorting algorithms

def bubble_sort(arr:list[int]):
    n = len(arr)

    for i in range(n):
        swapped = False

        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True

        if swapped == False: #early termination if array is already sorted
            break

    return arr


def selection_sort(arr:list[int]):
    n = len(arr)

    for i in range(n):
        min_idx = i

        for j in range(i+1,n):
            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[i],arr[min_idx] = arr[min_idx],arr[i]

    return arr

def insertion_sort(arr:list[int]):
    n = len(arr)

    for i in range(1,n):
        key = arr[i]
        j = i-1

        while j>=0 and arr[j]>key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr

def merge_sort(arr:list[int]):
    if len(arr)<=1:
        return arr

    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    sorted = []
    i=j=0

    while i < len(left) and j< len(right):
        if left[i]<right[j]:
            sorted.append(left[i])
            i+=1
        else:
            sorted.append(right[j])
            j+=1
    return sorted + left[i:] + right[j:]

def quick_sort(arr:list[int], start, stop):
    if start >= stop:
        return arr

    pivot, split = arr[stop], start

    for idx in range(start, stop):

        if arr[idx] <= pivot:

            arr[split], arr[idx] = arr[idx], arr[split]
            split += 1

    arr[split], arr[stop] = arr[stop], arr[split]
    quicksort(arr, start, split - 1)
    quicksort(arr, split + 1, stop)


#data structures
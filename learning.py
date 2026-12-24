#Searching algorithms
import math


def linear_search(numbers:list[int],query:int)->int:
    for i in len(numbers):
        if numbers[i-1] == query:
            return i-1
    return -1

def binary_search(sorted_numbers:list[int],query:int)->int: 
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


def jump_search(sorted_numbers:list[int],query:int)->int:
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


def interpolation_search(sorted_numbers:list[int],query:int)->int:
    low = 0
    high = len(sorted_numbers) - 1

    while low <= high and sorted_numbers[low] <= query <= sorted_numbers[high]
    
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

def bubble_sort(arr):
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
#Quick sort in python

#Function to find the partition position
def partition(A, low, high):
    
    #choosing the rightmost element as pivot
    pivot = A[high]
    
    #pointer for greater element
    i = low - 1
    
    #compare each element with the pivot
    for j in range(low, high):
        if A[j] <= pivot:
            #if element smaller than pivot is found
            #swap it with the greatest element pointed by i
            i = i + 1
            
            #swapping element at i with element j
            (A[i], A[j]) = (A[j], A[i])
        
        #swap the pivot element with the greater element specified by i
        (A[i + 1], A[high]) = (A[high], A[i + 1])
        
        #Return the position from where the partition is done
        return i + 1
    
#function to perform quicksort
def quickSort(A, low, high):
    if low < high:
        #find pivot element such that
        #element smaller than the pivot are on the left
        #element greater than the pivot are on the right
        pi = partition(A, low, high)
    
        #recursive call on the left of the pivot
        quickSort(A, low, pi - 1)
    
    #recursive call on the right of the pivot
        quickSort(A, pi + 1, high)

A = [8, 17, 22, 12, 0, 9, 16]
print("Unsorted array")
print(A)

n = len(A) - 1

quickSort(A, 0, n)

print("Sorted array")
print(A)
def solution_distinct(A):
    if not A:     # If the list is empty, return 0
        return 0
    count = 1
    
    A = sorted(A) # Sorts the list

    # Iterate through the sorted list and count distinct elements
    for i in range(1,len(A)): 
        if A[i-1] != A[i]:
            count+=1

    return count



def solution_max_product_three(A):
    A = sorted(A)

    # Return the max product of three numbers from the list. considering both the largest three numbers and the two smallest (which could be negative) with the largest number.
    return max(A[-1]*A[-2]*A[-3], A[-1]*A[0]*A[1])


def solution_triangle(A):
    A = sorted(A)

    # Check if any three consecutive numbers can form a triangle using the triangle inequality theorem
    for i in range(len(A) - 2):
        if A[i] + A[i + 1] > A[i + 2]: # If the sum of the two smaller sides is greater than the largest side, a triangle can be formed
            return 1

    return 0


def solution_abs_distinct(A):
    # Return the count of distinct absolute values in the list
    return len(set (abs(x) for x in A) )


def solution_count_triangles(A):
    A = sorted(A) 
    length = len(A)
    count = 0

    # Iterate through the sorted list to count triangles
    for i in range(length - 2):

        r = i + 2 # Initialize r to the index of the third side of the triangle

        # Iterate through the list to find valid triangles
        for j in range(i + 1, length - 1):
            while r < length and A[i] + A[j] > A[r]:
                r += 1
            count += r - j - 1 

    return count

print()

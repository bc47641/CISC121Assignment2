def solution_distinct(A):
    if not A:
        return 0
    count = 1
    
    A = sorted(A)

    for i in range(1,len(A)):
        if A[i-1] != A[i]:
            count+=1

    return count



def solution_max_product_three(A):
    max_product = 0
    A = sorted(A)

    return max(A[-1]*A[-2]*A[-3], A[-1],A[0],A[1])


def solution_triangle(A):
    A = sorted(A)

    for i in range(len(A) - 2):
        if A[i] + A[i + 1] > A[i + 2]:
            return 1

    return 0

def solution_abs_distinct(A):
    return len(set (abs(x) for x in A) )


def solution_count_triangles(A):
    A = sorted(A)
    length = len(A)
    count = 0


    for i in range(length - 2):

        r = i + 2

        for j in range(i + 1, length - 1):
            while r < length and A[i] + A[j] > A[r]:
                r += 1
            count += r - j - 1

    return count
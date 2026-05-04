def min_operations_to_equal():
    n = int(input().strip())
    A = list(map(int, input().split()))
    K = int(input().strip())
    remainder = A[0] % K
    for x in A:
        if x % K != remainder:
            print(-1)
            return
    B = [x // K for x in A]
    B.sort()
    median = B[n // 2]
    operations = sum(abs(x - median) for x in B)
    print(operations)

min_operations_to_equal()
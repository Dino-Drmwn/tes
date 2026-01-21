MOD = 1000000007

def matmul(A, B):
    return [
        [
            (A[0][0] * B[0][0] + A[0][1] * B[1][0]) % MOD,
            (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % MOD
        ],
        [
            (A[1][0] * B[0][0] + A[1][1] * B[1][0]) % MOD,
            (A[1][0] * B[0][1] + A[0][1] * B[1][1]) % MOD
        ]
    ]

def matpow(M, k):
    result = [[1, 0], [0, 1]] 
    while k > 0:
        if k % 2 == 1:
            result = matmul(result, M)
        M = matmul(M, M)
        k //= 2
    return result

a, b, c, d = map(int, input().split())
R0, B0 = map(int, input().split())
K = int(input())

A = [[a, b], [c, d]]

Ak = matpow(A, K)

Rk = (Ak[0][0] * R0 + Ak[0][1] * B0) % MOD
Bk = (Ak[1][0] * R0 + Ak[1][1] * B0) % MOD

print(Rk, Bk)

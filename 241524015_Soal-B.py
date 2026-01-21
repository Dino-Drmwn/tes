import math

p, q, r, s = map(int, input().split())

trace = p + s
det = p * s - q * r
disc = trace * trace - 4 * det
root = math.sqrt(disc)

lambda1 = (trace - root) / 2
lambda2 = (trace + root) / 2

if lambda1 > lambda2:
    lambda1, lambda2 = lambda2, lambda1
    
print(f"{lambda1:.2f} {lambda2:.2f}")
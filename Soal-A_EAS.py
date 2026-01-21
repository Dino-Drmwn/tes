A, B, C, D = map(int, input().split())

N = int(input())

for _ in range(N):
    x, y = map(int, input().split())
    
    x_new = A * x + C * y
    y_new = B * x + D * y
    
    print(x_new, y_new)
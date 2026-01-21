lambda1, x1, y1 = map(int, input().split())
lambda2, x2, y2 = map(int, input().split())

detP = x1 * y2 - y1 * x2 

invP00 =  y2 / detP
invP01 = -x2 / detP
invP10 = -y1 / detP
invP11 =  x1 / detP

PD00 = x1 * lambda1
PD01 = x2 * lambda2
PD10 = y1 * lambda1
PD11 = y2 * lambda2

T00 = PD00 * invP00 + PD01 * invP10
T01 = PD00 * invP01 + PD01 * invP11
T10 = PD10 * invP00 + PD11 * invP10
T11 = PD10 * invP01 + PD11 * invP11

print(f"{T00:.2f} {T01:.2f}")
print(f"{T10:.2f} {T11:.2f}")

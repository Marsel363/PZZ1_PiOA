a= 2
b = 1
c = 1
x1 = -2
x2 = 2
dx = 0.5

print("x\t F(x)")

x = x1
while x <= x2:
    if abs(x) < 1:
        F = x - a * b
    else:
        F = (x ** 2) / (a + c)

    print(f"{x}\t {round(F, 3)}")

    x = x + dx
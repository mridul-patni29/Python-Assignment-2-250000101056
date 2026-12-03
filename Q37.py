n = int(input("Enter an integer: "))
count = 0
t = abs(n)
if t == 0:
    count = 1
while t > 0:
    count += 1
    t //= 10
print("Number of digits =", count)

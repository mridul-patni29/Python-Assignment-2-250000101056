start = int(input("Enter start: "))
end = int(input("Enter end: "))
print("Prime numbers between", start, "and", end, ":")
for n in range(max(start, 2), end + 1):
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            break
    else:
        print(n, end=" ")
print()

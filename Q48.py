for i in range(1, 6):
    if i == 10:
        break
else:
    print("Loop completed without break (else executed)")
 
for i in range(1, 6):
    if i == 3:
        break
else:
    print("This will not be printed")
print("Second loop was broken, so else was skipped")

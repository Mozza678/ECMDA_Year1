startingNum = int(input("What number would you like to start with? "))
currentNum = startingNum
numberOfIterations = 1

while currentNum != 1:
    if currentNum % 2 == 0:
        currentNum /= 2
    else:
        currentNum = currentNum * 3 + 1
    numberOfIterations += 1
    print(int(currentNum))

print(f"{startingNum} took {numberOfIterations} iterations to reach 1")
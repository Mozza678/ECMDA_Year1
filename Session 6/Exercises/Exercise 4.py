n1 = 0
n2 = 1

fibonacciSequence = [n1,n2]

while fibonacciSequence[-1] + fibonacciSequence[-2] < 100:
    fibonacciSequence.append(fibonacciSequence[-1] + fibonacciSequence[-2])

print(fibonacciSequence)


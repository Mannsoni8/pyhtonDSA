num = int(input())

sumEven = 0
sumOdd = 0

while num > 0:
    dig = num % 10

    if dig % 2 == 0:
        sumEven += dig
    else:
        sumOdd += dig

    num = num // 10

print(sumEven, sumOdd)

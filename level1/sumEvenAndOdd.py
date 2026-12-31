num = int(input("Enter an number: "))
sumEven = 0
sumOdd = 0
b = num

while b > 0:
    dig = b % 10
    if dig % 2 == 0:
        sumEven += dig
    else:
        sumOdd += dig
    b = b // 10

print(f"Sum of even {sumEven}")
print(f"Sum of odd {sumOdd}")

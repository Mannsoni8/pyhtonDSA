num = int(input())
l = -1
s = -1

while num > 0:
    dig = num % 10

    if dig > l:
        s = l
        l = dig

    elif dig > s and dig != l:
        s = dig

    num = num // 10

print(s)

a, b = map(int, input().split())
x, y = a, b
while b != 0:
    temp = b
    b = a % b
    a = temp
gcd = a    
lcm = (x * y) // gcd
print(a, lcm)

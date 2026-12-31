a, b = map(int, input().split())

found_prime = False

for num in range(a, b + 1):

    if num < 2:
        continue

    is_prime = True
    i = 2

    while i * i <= num:
        if num % i == 0:
            is_prime = False
            break

        i += 1

    if is_prime:
        if found_prime:
            print(" ", end="")

        print(num, end="")
        found_prime = True

if not found_prime:
    print(-1)
else:
    print()

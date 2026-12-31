n = int(input())
isPrime = True

if n <= 1:
    isPrime = False
else:
    i = 2

    while i * i <= n:
       if n % i == 0:
          isPrime = False
          break

       i += 1

if isPrime:
    print("Prime")
else:
    print("Not Prime")

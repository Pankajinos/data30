def isPrime(x):
    if x < 2:
        return False
    for i in range(2, int(x**0.5) + 1):
        if x % i == 0:
            return False
    return True

Primes = []
for i in range(1,101):
    if isPrime(i):
        Primes.append(i)

f = open("Primes.md", "w")
f.write("# List of Prime Numbers from 1 to 100\n")
for prime in Primes:
    f.write(f"{prime}\n")
f.close()
print("Prime numbers have been written to Primes.md")

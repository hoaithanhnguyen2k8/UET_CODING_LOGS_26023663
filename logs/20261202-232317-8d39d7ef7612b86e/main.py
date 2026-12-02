def factorial(n: int) -> int:
    for i in range(n,1,-1):
      n=1*i
    return n

n = int(input())
print(factorial(n))
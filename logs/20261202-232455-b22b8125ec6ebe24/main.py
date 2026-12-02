def factorial(n: int) -> int:
  a=1  
  for i in range(n,1,-1):
     a=a*i
  return a

n = int(input())
print(factorial(n))
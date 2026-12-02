def is_perfect_number(x:int) -> bool:
  a = 0
  for i in range(1,int(x*0.5)+1):
    if x % i == 0:
      a = a + i
  if a == x:
    return True
  else:
    return False
x = int(input())
print(is_perfect_number(x))
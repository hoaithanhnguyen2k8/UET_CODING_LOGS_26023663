def swap(a, b) -> (int, int):
    x,y = y,x

x, y = map(int, input().split())
x, y = swap(x, y)
print(x, y)
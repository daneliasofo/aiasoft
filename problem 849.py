N = int(input())
a = list(map(int, input().split()))

min_value = min(a)
index = a.index(min_value)

print(min_value,index)
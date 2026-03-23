N = int(input())
a = list(map(int,input().split()))

count = 0
s = 0

for n in a:
    if n % 2 !=0:
        count +=1
        s += n 
if count == 0:
    print (-1)
else:
    print(count,s)
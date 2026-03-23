N = int(input())
a = list(map(int,input().split()))

odd_numbers = []


for n in a:
    if n % 2 !=0:
        odd_numbers.append(n)
        
if len(odd_numbers)== 0:
    print (-1)
else:
    print(min(odd_numbers))
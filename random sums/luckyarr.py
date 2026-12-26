t = int(input())

for i in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    min_val = min(arr)

    if arr.count(min_val)%2==1 :
        print("Lucky")
    else:
        print("Unlucky")
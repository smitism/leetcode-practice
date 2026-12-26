x,op,y,eq,z = input().split()

x = int(x)
y = int(y)
z = int(z)

if op=="+":
    ans = x+y
elif op=="-":
    ans = x-y
elif op=="*":
    ans = x*y
else:
    ans = int(x/y)

if ans==z:
    print("Yes")
else:
    print(ans)
def solve():
    n = int(input())
    s = list(map(float,input().split()))
    print(f"{sum(s)/n:.7f}")

if __name__=='__main__':
    solve()

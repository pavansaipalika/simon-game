r=5
c=5
dp=[[0]*(c+1)for a range(r+1)]
for i in range (1,r+1):
    for j in range(1,c+1):
        if i==1 and j==1:
            dp[i] [j]=11
            continue
        dp[i][j]= dp[i-1][j] + dp[i][j-1]
print       

# 3. Matrix multiplication using lists

A=[[4,5],
   [9,9]]
B=[[5,6],
   [7,8]]
result=[[0,0],[0,0]]
for i in range(len(A)):
    for j in range(len(B[0])):
        for k in range(len(B)):
            result[i][j]+=A[i][k]*B[k][j]
print("ANS: ",result)
for r in result:
    print(r)

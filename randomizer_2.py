import time

controlArr = ((1,-1,1,-1),(1,-1,-1,1),(-1,1,-1,1),(-1,1,1,-1))
seed = int(time.time())
transition = int()
for i in range(200):
    j = i % 4
    k = seed % 4
    print(f"{k+1}: {seed}")
    if(i == 0):
        transition = controlArr[j][k]
    elif transition > 0:
        transition = controlArr[j][k]
    else:
        transition = controlArr[k][j]
    seed = seed + (j+1)*(((k+1)%3)+1)*transition

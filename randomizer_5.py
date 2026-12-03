import time, random

controlArr = ((1,-1,1,-1),(1,-1,-1,1),(-1,1,-1,1),(-1,1,1,-1))
multiplierArr = (1, 2, 3, 5, 6, 7, 14)
seed = int(time.time())
random.seed(seed)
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
    seed = seed + multiplierArr[i%7]*(random.randint(0,3))*transition

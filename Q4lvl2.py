m = 0
                                      #checking in reverse make the process fasst!!!
for i in range(999, 99, -1):
    for j in range(999, 99, -1):
        print(i,j)
        c = i*j
        n = c
        s = 0

        while n > 0:                  #extracting digits 
            d = n % 10
            s = s*10 + d
            n = n//10

        if s == c:                  #directly checking for max 
            if s > m:
                m = s

print(m)

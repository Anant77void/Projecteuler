#problem no 1
sum=0
l=0
for i in range(1,669000):
    l=i*i
    if l%2!=0:                 #condtion for checking the odd no !!
        sum=sum+l
    l=0        
print("sum of odd sq num",sum)


a=1 
b=2
s=0
f=[]
while a<=4000000:  
    if a%2==0:  # checks the even condition 
        s=s+a
    temp=a+b
    a=b         #updating the a value
    b=temp
print(s)        

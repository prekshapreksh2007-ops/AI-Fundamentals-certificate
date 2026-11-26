a = 0
b = 1
count = 0
c = 1

while count < n:
    print(a)
    c = a+b
    a=b
    b=c
    c+=1
    count +=1
print("total iterations:")
print(c)    
    
 
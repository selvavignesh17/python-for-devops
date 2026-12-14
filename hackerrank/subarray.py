s =[1, 2, 1, 3, 2]
count = 0 
n = len(s)
m=2
d=3
    
for i in range (n - m+1): # Here m is equal to length should be 5 - 2 + 1 = 4 loop will iterate 4 times.
    segment = sum(s[i : m+i]) # this sum fucntion will take the 0 th and 1st element and so on ... if m is 2.
    if(segment == d):      
            count += 1
    
print(count)

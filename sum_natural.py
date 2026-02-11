""" sum of first natural numbers:
1+2+3+4+5..........+n=? """

n = int(input("enter the value of terms"))

sum = 0 
i = 1

while i<=n:
    sum += i
    i+=1
print("\nSum =",sum)
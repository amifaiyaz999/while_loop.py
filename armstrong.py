# take input from the user 
num = int(input("enter a number: "))

sums = 0
size = len(str(num))
#find the sum of the cube of each digit
temp = num
while num > 0:
    last_digit = num % 10
    sums += last_digit ** size
    num  //=10
if temp == sums:
    print(temp,"is an armstrong number")
else:
    print(temp,"is not an armstrong number")        
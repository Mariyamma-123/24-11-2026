#Write a program to print numbers from 1 to 20 using a for loop.
'''for i in range(1,21):
    print(i)'''

#Write a program to find the sum of all even numbers from 1 to 50.
'''total=0
for i in range(1,51):
    if i%2==0:
        total=total+i
print("Sum =",total)'''

#Write a program to print the multiplication table of a number entered by the user.
'''num=int(input("enter a number:"))
for i in range(1,11):
    mul=num*i
    print(f'{num} X {i}={mul}')'''

#Write a program to count how many positive numbers are present in a list.
'''list1=[-10,20,-30,40,50]
count=0
for i in list1:
    if i>0:
        count=count+1
print("count of positive numbers in the list is:",count)'''

#Write a program to calculate the sum of all numeric digits present in a string.
'''string=input("enter a string:")
sum=0
for i in string:
    if i.isdigit():
        sum=sum+int(i)
print("sum of all numeric digits  present in the string is:",string,sum)'''

# write a program to print numbers from 10 to 1 using a while loop.
'''i=10
while i>=1:
    print(i)
    i=i-1'''

# write a program to calculate the sum of digits of a given number:
'''num=int(input("enter a number:"))
total=0
while num>0:
    digit=num%10
    total=total+digit
    num=num//10
    print("sum of digits:",total)'''

# write a program to count the total number of digits in a given number.
'''num=int(input("enter a number:"))
count=0
while num>0:
    num=num//10
    count=count+1
    print("total number of digits in the given number is:", count)'''

# write a program to calculate the factorial of a number using a while loop.
'''num=int(input("enter a number: "))
factorial=1
i=1
while i<=num:
    factorial=factorial*i
    i=i+1
    print("factorial of the given number is:", factorial)'''


#write a program toprint all odd numbers 1 and a number entered by the user.
n = int(input("Enter a number: "))
for i in range(1, n + 1):
    if i % 2 != 0:
        print(i)

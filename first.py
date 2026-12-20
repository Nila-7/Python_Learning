print("Hello, World!")
print("My name is Nila") 
print(5 + 3) 

name = "Nila"
age = 21 
height = 5.4 
is_student = True 

print(name) 
print(type(age))

name = input("Enter your name: ") 
age = int(input("Enter your age: ")) 

print("Hello," , name) 
print("Next year you will be", age + 1) 

a = 17 
b = 5 
print(a + b)
print(a - b)
print(a * b) 
print(a / b)
print(a // b) 
print(a % b) 
print(a ** b) 

marks = int(input("Enter your marks: ")) 

if marks >= 90: 
    print("Grade A") 
elif marks >= 75: 
    print("Grade B") 
elif marks >= 60: 
    print("Grade C") 
else: 
    print("Fail")
    
    
year = int(input("Enter a year: ")) 
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0): 
    print("Leap year") 
else: 
    print("Not a leap year")
    
    
for i in range(1, 6): 
    print(i)
    
    
count = 1 
while count <= 5: 
    print(count) 
    count = count + 1



number = int(input("Enter a number: ")) 
total = 0 
while number > 0: 
    last_digit = number % 10 
    total = total + last_digit 
    number = number // 10 
    
print("Sum of digits:", total) 

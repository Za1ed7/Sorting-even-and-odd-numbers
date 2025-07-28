numbers =[]
even_numbers = []
odd_numbers = []

for i in range(4) :
    num = int(input("Enter numbers  : ")) 
    numbers.append(num)
    
for num  in numbers :
    if num % 2==0 :
        even_numbers.append(num)
    else :
        odd_numbers.append(num)
print("Even numbers : ",   even_numbers)
print("Individual numbers : ",   odd_numbers)

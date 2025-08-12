def even_number():
    num_1 = int(input("Enter your number:"))
    for i in range(1): 
        if num_1 % 2 == 1:
         print(num_1,"is not an even number!")
        elif num_1 % 2 != 1:
           print(num_1,"is an even number")
even_number()
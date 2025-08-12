def prime_number():
    num_1 = int(input("Enter your number:"))
    for i in range(1): 
        if num_1 % 2 != 0:
          print(num_1,"is not a prime number:")
        elif num_1 % 2 == 1:
           print(num_1,"is a prime number")  

prime_number()
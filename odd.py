def odd_number():
    num_1 = int(input("Enter your number:"))
    for i in range(1): 
        if num_1 % 2== 0:

          print(num_1,"is not an odd number!")
        elif num_1 % 2 != 0:
           print(num_1,"is an odd number")

odd_number()
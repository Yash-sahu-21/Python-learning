 #VWrite a function to find the largest of three numbers.

def find_largest (num1, num2, num3 ):
    if (num1 >= num2) and (num1 >= num3):
        largest = num1
    elif (num2 >= num1) and (num2 >= num3):
        largest = num2
    else:
        largest = num3
    return largest

num1 = float (input("ENTER 1st NUMBER :"))
num2 = float (input("ENTER 2nd NUMBER :"))
num3 = float (input("ENTER 3rd NUMBER :"))

print (f"LARGEST NUMBER IS : {find_largest(num1, num2, num3)}")
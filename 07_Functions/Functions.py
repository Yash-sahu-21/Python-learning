# functions

def hello (name):
    print (f"hello {name}")

name = input ("enter your name: ")
hello(name )


def welcome ():
    print (f"khamma ghani ")

welcome()

####################################################

# RECURSIVE FUNCTION 
def show (n):
   if (n==0):
       return
   print (n)
   show(n-1)
n = int(input("Enter a number: "))
show (n)

#####################################################
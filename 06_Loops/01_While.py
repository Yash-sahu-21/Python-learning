# WHILE LOOP 

# PRINT HELLO 5 TIMES

count= 1
while count <= 5:
    count += 1
    print("hello")

print("************************")

# PRINT NUMBERS FORM 1 TO 10 (PRACTICE -1)

P = 0
while P <=10 :
    print (P)
    P +=1

print("************************")

# PRINT NUMBERS FROM 40 TO 20 (PRACTICE -2)

x = 40
while 20<=x<=40 :
   print (x)
   x -=1  


print("************************")

# QUE - search for a number z in tuple using loops ;   (PRACTICE -3)

nums = (1, 4, 7, 8, 45, 23, 67, 65, 86, 13, 87, 24, 1)


Z = int(input("ENTRE NUMBER TO SEARCH : "))

found = False
 
i = 0
while i < len (nums) :
    if nums[i] == Z :
       print ("FOUND AT INDEX ",i)
       found= True

    i += 1
    
if not found :
    print (" not found ! ")       
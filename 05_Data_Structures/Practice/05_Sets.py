
setA={'a','b','c','d','a','b','z'}
setB={'a','f','b','c','d','a','b','z'}

setB.discard('c')
print(setB)
setA.update('g')

setA.remove('z')

print(setA)

set_A_u_B =setA.union(setB)
print(set_A_u_B)

set_A_n_B = setA.intersection(setB)
print(set_A_n_B)

if 'a' in set_A_n_B :
 print("Found ✅ ")
else :
 print ("Not_Found ❌")




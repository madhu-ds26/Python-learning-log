# how to find address
num = 5
print(id(num))
a = 10
b = a
print(b)
print(id(a))
print(id(b))

# now we change b into k and assign 10 to k
k = 10
print(id(k))

# now we assign new value to a
a = 8
print(id(a))

# we get a new address for a, but this does not affect the 5th line as we have entered b=a; the value of b remains unchanged
print(id(b))

# now we assign k=a
k = a
print(id(k))

# now we change value of b
b = 6
print(id(b))

# now value 10 is not used anywhere; therefore in python we have a concept called garbage collection (10 becomes eligible to be removed)

PI = 3.14
# by convention we don't change the value of a constant
print(PI)

# knowing the type
print(type(PI))
print(type(a))

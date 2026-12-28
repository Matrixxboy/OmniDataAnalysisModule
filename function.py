

def returnNvalue(a=2,b=2):
    new_a = a*a
    new_b = b+b

    return_value = "noting" 
    return new_a, new_b

print_a , print_b = returnNvalue(4,5)

print("The value of a is:", print_a)
print("The value of b is:", print_b)
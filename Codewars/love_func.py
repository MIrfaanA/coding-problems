"""
Timmy and Sarah pick a flower each. They are in 
love if one flower has an even number of petals and 
the other has an odd number.
Write a function that will take the number of petals of 
each flower and return true if they are in love and false if
 they aren't.
"""

def lovefunc(flower1, flower2):
    if flower1 % 2 != 0 and flower2 % 2 == 0:
        return True
    elif flower2 % 2 != 0 and flower1 % 2 == 0:
        return True
    else:
        return False
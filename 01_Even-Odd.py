# Given a number n, check whether it is even or odd. Return true for even and false for odd

def isEven(n):
    #taking a number
    if(n & 1) == 0:
        return True
    else:
        return False
    
#  Make a multiplier closure function which returns back a function that can 
# be passed any 
# number to multiply by the factor given before.
# For example:
# make_double = multiply(2)
# make_double(5) # should print "10"

def make_multiplier(factor):
    def multiplier(num):
        return num*factor
    return multiplier


make_double = make_multiplier(2)
print(make_double(5))
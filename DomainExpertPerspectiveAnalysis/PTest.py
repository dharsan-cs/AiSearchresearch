import math

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

wu = 0.4
wr = 0.4
wa = 0.2

del_u = 0.1
del_r = 0.1
del_a = 0.4

p_pa = sigmoid( 4*( wu*del_u + wr*del_r + wa*del_a ) )

print( "prob(pa) = ",p_pa  ,"prob(pb) = ", 1 - p_pa )
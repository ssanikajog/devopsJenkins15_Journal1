import sys
if len(sys.argv) == 4:
    p = int(sys.argv[1])
    t = int(sys.argv[2])
    r = int(sys.argv[3])
else:
    p = 3000
    t = 3
    r = 6

si = (p*t*r)/100

print("principal amount: ", p)
print("time period: ", t)
print("rate of interest: ", r)
print("Simple Interest: ", si)

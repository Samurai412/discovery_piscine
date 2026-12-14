#!/usr/bin/env python3
fnum = float(input("Enter the first number: "))
snum = float(input("Enter the second number: "))
res = fnum*snum

if res > 0:
    sign = "Positive"
elif res < 0:
    sign = "Negative"
else:
    sign = "Zero"

print(f"Result is {sign} \n{fnum} x {snum} = { res }")
#!/usr/bin/env python3
fnum = int(input("Enter the first number"))
snum = int(input("Enter the second number"))

print(f"{fnum} + {snum} = {fnum+snum}")
print(f"{fnum} - {snum} = {fnum-snum}")
print(f"{fnum} * {snum} = {fnum*snum}")

if snum==0:
    div = "Undefinied division"
else:
    div = fnum/snum
print(f"{fnum} / {snum} = {div}")



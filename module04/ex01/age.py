#!/usr/bin/env python3
age = int(input("Enter your age: "))
future = [10, 20, 30]

print(f"You are currently {age} years old")
for i in future:
    print(f"In {i} years, you will be {i+age} years old")

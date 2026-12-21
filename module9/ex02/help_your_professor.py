#!/usr/bin/env python3


def average(grades:dict):
    if not grades: return 0
    return sum(grades.values())/len(grades)

class_3B = {
"marine": 18,
"jean": 15,
"coline": 8,
"luc": 9
}
class_3C = {
"quentin": 17,
"julie": 15,
"marc": 8,
"stephanie": 13
}

class_3A = {}
print(f"Average for class 3B: {average(class_3B)}.")
print(f"Average for class 3C: {average(class_3C)}.")
print(f"Average for class 3A: {average(class_3A)}.")
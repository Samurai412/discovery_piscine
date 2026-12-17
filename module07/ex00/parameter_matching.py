#!/usr/bin/env python3
import sys

if len(sys.argv) == 2:
    to_match = sys.argv[1]
    user_inp = input("What was the parameter? ")
    print("Good job!" if to_match == user_inp else "Nope, sorry...")
else:
    print("none")
#!/usr/bin/env python3
import sys

if len(sys.argv)==3:
    if int(sys.argv[1])<int(sys.argv[2]):
        arr = []
        for i in range(int(sys.argv[1]), int(sys.argv[2])+1):
            arr.append(i)
        print(arr)
    else:
        print("First parameter must be smaller than the second one")
else:
    print ("none")
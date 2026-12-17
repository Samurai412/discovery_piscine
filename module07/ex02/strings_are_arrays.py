#!/usr/bin/env python3
import sys

if len(sys.argv)==2 and 'z' in sys.argv[1]:
    for i in sys.argv[1]:
        if i=='z':
            print("z", end="") 
else:
    print("none")
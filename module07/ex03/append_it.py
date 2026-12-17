#!/usr/bin/env python3
import sys

if len(sys.argv)>1:
    for i in sys.argv[1:]:
        if i.endswith("ism"):
            continue
        else:
            print(i+"ism")
else:
    print("none")
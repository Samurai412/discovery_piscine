#!/usr/bin/env python3
import sys
if len(sys.argv) != 3:
    print("none")
    sys.exit()
kw = sys.argv[1]
word = sys.argv[2]

print(word.count(kw))
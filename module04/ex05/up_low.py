#!/usr/bin/env python3

text = input("What's the text? ")
new=""
for i in text:
    if ord(i) >= 97:
        i=chr(ord(i)-32)
        new+=i
    else:
        i=chr(ord(i)+32)
        new+=i
print(new)

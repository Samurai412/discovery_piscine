#!/usr/bin/env python3
password = "This is a secret... shush"

attempt = input("ENTER PASSWORD")

if attempt == password:
    print("ACCESS GRANTED")
else:
    print("ACCESS DENIED")
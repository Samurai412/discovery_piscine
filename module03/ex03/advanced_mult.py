#!/usr/bin/env python3
counter = 0
inner_counter = 0

while counter != 11:
    print(f"\nTable of {counter}: ", end="")
    inner_counter = 0

    while inner_counter != 11:
        print(f"{counter*inner_counter}", end=" ")
        inner_counter+=1
    counter +=1

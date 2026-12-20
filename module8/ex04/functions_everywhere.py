#!/usr/bin/env python3

import sys

def shrink(string:str):
    return string[:8]
def enlarge(string:str) -> str:
    str_len = len(string)
    while str_len < 8:
        string+='Z'
        str_len+=1
    print(string)




def main():

    if not sys.argv[1:]:
        print("none")
    else:
        for i in sys.argv[1:]:
            if len(i) > 8:
                shrink(i)
            elif len(i) < 8:
                enlarge(i)
            else:
                print(i)

if __name__ == "__main__":
    main()
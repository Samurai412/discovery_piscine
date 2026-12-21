#!/usr/bin/env python3


def find_the_redheads(family:dict):
    red_hairs = dict(filter(lambda red: red[1] == "red", family.items()))
    return list(red_hairs)

dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}
print(find_the_redheads(dupont_family))
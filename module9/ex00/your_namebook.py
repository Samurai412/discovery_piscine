#!/usr/bin/env python3


def array_of_names(names:dict):
    arr = []
    for first, last in names.items():
        full_names = f"{first.capitalize()} {last.capitalize()}"
        arr.append(full_names)
    return arr


persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}
print(array_of_names(persons))
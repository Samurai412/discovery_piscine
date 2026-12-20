#!/usr/bin/env python3
import sys


def downcase_it(s: str) -> str:
    return s.lower()


def main() -> None:
    params = sys.argv[1:]

    if not params:
        print("none")
        return

    for i in params:
        print(downcase_it(i))


if __name__ == "__main__":
    main()
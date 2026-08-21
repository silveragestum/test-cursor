#!/usr/bin/env python3
"""Prompt for a name and age, then print a greeting."""


def main() -> None:
    name = input("Please enter your name: ").strip()
    age = input("Please enter your age: ").strip()
    print(f"Hello, {name}! You are {age} years old.")


if __name__ == "__main__":
    main()

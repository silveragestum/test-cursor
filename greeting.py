#!/usr/bin/env python3
"""Prompt for a name and age, then greet based on adulthood."""

ADULT_AGE = 18


def main() -> None:
    name = input("Please enter your name: ").strip()
    age_text = input("Please enter your age: ").strip()

    try:
        age = int(age_text)
    except ValueError:
        print(f"Hello, {name}! '{age_text}' is not a valid age.")
        return

    print(f"Hello, {name}! You are {age} years old.")
    if age >= ADULT_AGE:
        print("You are an adult.")
    else:
        print("You are not an adult yet.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Prompt for a name and age, then greet based on adulthood."""

ADULT_AGE = 18


def greeting_messages(name: str, age_text: str) -> list[str]:
    """Return greeting lines for a name and age string."""
    name = name.strip()
    age_text = str(age_text).strip()

    try:
        age = int(age_text)
    except ValueError:
        return [f"Hello, {name}! '{age_text}' is not a valid age."]

    messages = [f"Hello, {name}! You are {age} years old."]
    if age >= ADULT_AGE:
        messages.append("You are an adult.")
    else:
        messages.append("You are not an adult yet.")
    return messages


def main() -> None:
    name = input("Please enter your name: ").strip()
    age_text = input("Please enter your age: ").strip()
    for line in greeting_messages(name, age_text):
        print(line)


if __name__ == "__main__":
    main()

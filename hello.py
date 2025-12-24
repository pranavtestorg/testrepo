#!/usr/bin/env python3
"""
A simple hello world script for the test repository.
"""


def greet(name="World"):
    """
    Return a greeting message.
    
    Args:
        name: The name to greet (default: "World")
    
    Returns:
        A greeting string
    """
    return f"Hello, {name}!"


def main():
    """Main function to run the script."""
    print(greet())
    print(greet("GitHub"))


if __name__ == "__main__":
    main()

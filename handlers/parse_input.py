"""Module for parsing user input."""


def parse_input(user_input):
   
    # Split input: first word is command, rest are arguments
    cmd, *args = user_input.split()
    # Normalize command to lowercase
    cmd = cmd.lower().strip()
    return cmd, args

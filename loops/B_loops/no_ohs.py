# Write a function `no_ohs(text)` that prints each character of the string except 'o'.
# The function does not return a value, just prints.

def no_ohs(text):
    for character in text:
        if character != 'o':
            print(character)

# Example:
no_ohs("code")
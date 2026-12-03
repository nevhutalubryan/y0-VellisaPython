# Write a function `five_multiples_of(n)` that prints the first five multiples of n.
# The function does not return a value, just prints.

# Example:

def five_multiples_of(n):
    for i in range(1, 6):
        print(n * i)

five_multiples_of(3)
print("...........")
five_multiples_of(7)
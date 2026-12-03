# Write a function `string_repeater(text, n)` that returns a new string
# consisting of `text` repeated `n` times.
def string_repeater(text, n):
    result = ""
    for _ in range(n):
        result += text
    return result   

string_repeater("q", 4)  #-> 'qqqq'
string_repeater("go", 2) #-> 'gogo'
string_repeater("tac", 3) #-> 'tactactac'
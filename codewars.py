# Solution: Even or odd
def even_or_odd(number):
    return "Even" if number%2==0 else "Odd"


# Solution: Convert a Number to a String
def number_to_string(num):
    return str(num)


# Solution: Remove String Spaces
def no_space(x):
    return x.replace(" ", "")

# Solution: Vowel Count
# Without using loop
def get_count(sentence):
    return len(sentence) - len(sentence.replace("a","").replace("e","").replace("i","").replace("o","").replace("u",""))

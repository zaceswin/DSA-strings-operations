import time

# function to reverse a string
def reverse_string(s):
    reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str   # build string manually
    return reversed_str


# function to count frequency of characters
def count_frequency(s):
    freq = {}

    for char in s:
        if char in freq:
            freq[char] = freq[char] + 1
        else:
            freq[char] = 1

    return freq


# main program
text = input("Enter a string: ")

start = time.time()

# convert to lowercase (simple normalization)
text = text.lower()

# reverse the string
rev = reverse_string(text)

# remove spaces (basic optimization idea)
text_no_space = ""
for ch in text:
    if ch != " ":
        text_no_space += ch

# count frequency
frequency = count_frequency(text_no_space)

end = time.time()

# output results
print("\nOriginal string:", text)
print("Reversed string:", rev)

print("\nCharacter frequency:")
for key in frequency:
    print(key, ":", frequency[key])

print("\nTime taken:", end - start)

class Reverse:
    def __init__(self, s=""):  # constructor with default value
        self.s = s

    def reverse_string(self):
        return self.s[::-1]  # slicing method to reverse string


# Taking input from user
word = input("Enter a word: ")

# Creating object and assigning user input to s
obj = Reverse(word)

# Printing reversed string
print("Reversed string:", obj.reverse_string())

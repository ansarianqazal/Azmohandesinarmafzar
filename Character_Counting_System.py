print("===== Character Counting System =====")

text = input("Enter a sentence or text: ")

uppercase_count = 0
lowercase_count = 0
digit_count = 0
letter_count = 0
space_count = 0
special_count = 0

for char in text:
    if char.isupper():
        uppercase_count += 1
        letter_count += 1
    elif char.islower():
        lowercase_count += 1
        letter_count += 1
    elif char.isdigit():
        digit_count += 1
    elif char.isspace():
        space_count += 1
    else:
        special_count += 1

print("\n===== Text Statistics =====")
print("Total characters:", len(text))
print("Letters:", letter_count)
print("Uppercase letters:", uppercase_count)
print("Lowercase letters:", lowercase_count)
print("Digits:", digit_count)
print("Spaces:", space_count)
print("Special characters and punctuation:", special_count)

while True:
    character = input("\nEnter a character to count (or type 'exit' to quit): ")

    if character.lower() == "exit":
        print("Goodbye!")
        break

    if len(character) != 1:
        print("Please enter exactly one character.")
    else:
        print("The character", repr(character), "appears", text.count(character), "time(s).")

ch = input("Enter a character: ")
if ch.isalpha() and len(ch) == 1:
    if ch.lower() in "aeiou":
        print(ch, "is a vowel")
    else:
        print(ch, "is a consonant")
else:
    print("Please enter a single alphabet")

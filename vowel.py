
# Program to classify a character as vowel, consonant or neither

ch = input("Enter a single character: ")

if ch.isalpha():   # check if it is an alphabet
    if ch.lower() in ['a', 'e', 'i', 'o', 'u']:
        print(ch, "is a Vowel")
    else:
        print(ch, "is a Consonant")
else:
    print(ch, "is Neither a vowel nor a consonant")

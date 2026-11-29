edo_dictionary = {
    'hello': "Vbe'ee",
    'good morning': "Ob'okhian",
    'good afternoon': "Ob'avan",
    'good evening': "Ob'oyo",
    'thank you': 'U rese',
    'please': 'Yare',
    'water': 'Amen',
    'food': 'Evbare',
    'house': 'Owa',
    'mother': 'Iye',
    'father': 'Erha',
    'child': 'Omo',
    'king': 'Oba',
    'man': 'Okpia',
    'woman': 'Okhuo',
    'friend': 'Ose',
    'love': 'Uhunmwun',
    'god': 'Osanobua',
    'money': 'Igho',
    'market': 'Eki'
}

print("===== ENGLISH TO EDO DICTIONARY =====")
print("Available language: Edo")

choice = input("Select a language to translate to: ")
choice = choice.lower().strip()

if choice == "edo":
    selected_dictionary = edo_dictionary
    language = "Edo"
else:
    print("Invalid choice. Please type Edo.")
    selected_dictionary = None

if selected_dictionary != None:
    print("\nYou selected", language)
    print("Available words are:")
    for word in selected_dictionary:
        print(word)

    word = input("\nEnter English word to translate: ")
    word = word.lower().strip()

    if word in selected_dictionary:
        print("Translation in", language, "is:", selected_dictionary[word])
    else:
        print("Word not found in dictionary")

    print("Thank you for using the dictionary.")
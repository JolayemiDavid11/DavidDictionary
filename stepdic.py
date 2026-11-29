idoma_dictionary = {
    'hello': 'Nna',
    'good morning': 'Nma ochi',
    'good afternoon': 'Nma eno',
    'good evening': 'Nma one',
    'thank you': 'Ahinya',
    'please': 'Abeg',
    'water': 'Enyi',
    'food': 'Oje',
    'house': 'Ole',
    'mother': 'Ene',
    'father': 'Ada',
    'child': 'Oyi',
    'king': 'Oche',
    'man': 'Okpo',
    'woman': 'Onya',
    'friend': 'Oche',
    'love': 'Ife',
    'god': 'Owoicho',
    'money': 'Okpoho',
    'market': 'Eke'
}

print("===== ENGLISH TO IDOMA DICTIONARY =====")
print("Available language: Idoma")

choice = input("Select a language to translate to: ")
choice = choice.lower().strip()

if choice == "idoma":
    selected_dictionary = idoma_dictionary
    language = "Idoma"
else:
    print("Invalid choice. Please type Idoma.")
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
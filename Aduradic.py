igbo_dictionary = {
    'hello': 'Ndewo',
    'good morning': 'Ututu oma',
    'good afternoon': 'Ehihie oma',
    'good evening': 'Mgbede oma',
    'thank you': 'Daalu',
    'please': 'Biko',
    'water': 'Mmiri',
    'food': 'Nri',
    'house': 'Ulo',
    'mother': 'Nne',
    'father': 'Nna',
    'child': 'Nwa',
    'king': 'Eze',
    'man': 'Nwoke',
    'woman': 'Nwanyi',
    'friend': 'Enyi',
    'love': 'Ihunanya',
    'god': 'Chineke',
    'money': 'Ego',
    'market': 'Ahia'
}

print("===== ENGLISH TO IGBO DICTIONARY =====")
print("Available language: Igbo")

choice = input("Select a language to translate to: ")
choice = choice.lower().strip()

if choice == "igbo":
    selected_dictionary = igbo_dictionary
    language = "Igbo"
else:
    print("Invalid choice. Please type Igbo.")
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
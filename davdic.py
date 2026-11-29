hausa_dictionary = {
    'hello': 'Sannu',
    'good morning': 'Ina kwana',
    'good afternoon': 'Ina wuni',
    'good evening': 'Ina yamma',
    'thank you': 'Na gode',
    'please': 'Don Allah',
    'water': 'Ruwa',
    'food': 'Abinci',
    'house': 'Gida',
    'mother': 'Uwa',
    'father': 'Uba',
    'child': 'Yaro',
    'king': 'Sarki',
    'man': 'Namiji',
    'woman': 'Mace',
    'friend': 'Aboki',
    'love': 'Kauna',
    'god': 'Allah',
    'money': 'Kudi',
    'market': 'Kasuwa'
}

print("===== ENGLISH TO HAUSA DICTIONARY =====")
print("Available language: Hausa")

choice = input("Select a language to translate to: ")
choice = choice.lower().strip()

if choice == "hausa":
    selected_dictionary = hausa_dictionary
    language = "Hausa"
else:
    print("Invalid choice. Please type Hausa.")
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
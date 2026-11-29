
yoruba_dictionary = {
    "Hello": "Ẹ n lẹ",
    "Book": "Ìwé",
    "School": "Ilé-ẹ̀kọ́",
    "Water": "Omi",
    "Food": "Oúnjẹ",
    "Computer": "Kọ̀ǹpútà",
    "Teacher": "Olùkọ́",
    "Student": "Akẹ́kọ̀ọ́",
    "House": "Ilé",
    "Love": "Ìfẹ́",
    "Friend": "Ọ̀rẹ́",
    "Table": "Tábìlì",
    "Chair": "Àga",
    "Pen": "Pẹ́ńsù",
    "Sun": "Òòrùn",
    "Moon": "Òṣùpá",
    "Car": "Ọkọ̀ ayọ́kẹ́lẹ́",
    "Apple": "Ápù",
    "Family": "Ẹbí",
    "Music": "Orin"
}

print("====================================")
print("   ENGLISH TO YORUBA DICTIONARY   ")
print("====================================")

print("\nAvailable English words:")

for word in yoruba_dictionary:
    print(word)

print("\nType 'exit' to close the dictionary.")

while True:
    search_word = input("\nEnter an English word: ").strip()

    if search_word.lower() == "exit":
        print("\nThank you for using the dictionary!")
        break

    found = False

    for english, yoruba in yoruba_dictionary.items():
        if search_word.lower() == english.lower():
            print("Yoruba Translation:", yoruba)
            found = True
            break

    if not found:
        print("Sorry, this word is not in the dictionary.")

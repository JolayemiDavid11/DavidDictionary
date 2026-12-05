
import tkinter as tk
from tkinter import ttk
import ast
import os
import re

languages = {}

files = {
    "Hausa": ("davdic.py", "hausa_dictionary"),
    "Yoruba": ("Dictionary.py", "yoruba_dictionary"),
    "Igbo": ("Aduradic.py", "igbo_dictionary"),
    "Idoma": ("stepdic.py", "idoma_dictionary"),
    "Edo": ("Damdic.py", "edo_dictionary")
}

for language, (filename, name) in files.items():
    try:
        path = os.path.join(os.path.dirname(__file__), filename)

        with open(path, "r", encoding="utf-8") as file:
            code = file.read()

        match = re.search(
            rf"\b{re.escape(name)}\s*=\s*(\{{.*?\}})",
            code,
            re.DOTALL
        )

        if match:
            languages[language] = ast.literal_eval(match.group(1))

    except (OSError, ValueError, SyntaxError):
        print(filename, "could not be loaded")


def translate():
    word = entry.get().strip().casefold()
    source = from_lang.get()
    target = to_lang.get()

    if not word:
        result.config(text="Enter a word")
        return

    if source == target:
        result.config(text=entry.get())
        return

    english = word

    if source != "English":
        english = None

        for key, value in languages[source].items():
            if str(value).casefold() == word:
                english = key
                break

    if english is None:
        result.config(text="Word not found")
    elif target == "English":
        result.config(text=english)
    else:
        result.config(
            text=languages[target].get(
                english, "Translation not available"
            )
        )


window = tk.Tk()
window.title("Multilingual Dictionary")
window.geometry("500x350")

tk.Label(
    window,
    text="MULTILINGUAL DICTIONARY",
    font=("Arial", 17, "bold")
).pack(pady=20)

options = ["English"] + list(languages.keys())

from_lang = tk.StringVar(value="English")
to_lang = tk.StringVar(
    value=options[1] if len(options) > 1 else "English"
)

tk.Label(window, text="Translate From").pack()

ttk.Combobox(
    window,
    textvariable=from_lang,
    values=options,
    state="readonly"
).pack(pady=5)

tk.Label(window, text="Translate To").pack()

ttk.Combobox(
    window,
    textvariable=to_lang,
    values=options,
    state="readonly"
).pack(pady=5)

entry = tk.Entry(window, width=30)
entry.pack(pady=15)

tk.Button(
    window,
    text="Translate",
    command=translate
).pack()

result = tk.Label(
    window,
    text="Translation will appear here",
    font=("Arial", 12)
)
result.pack(pady=20)

window.mainloop()

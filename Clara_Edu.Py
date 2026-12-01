from deep_translator import GoogleTranslator, MyMemoryTranslator
from deep_translator import GoogleTranslator
glossary = {
    "fafsa": "Formulario para pedir ayuda financiera para la universidad.",
    "gpa": "El promedio de las calificaciones del estudiante.",
    "deadline": "Fecha limite: el ultimo dia para hacer algo.",
    "scholarship": "Beca: dinero para estudiar que no se paga.",
    "permission slip": "Hoja de permiso que el padre firma.",
    "transcript": "Documento con las clases y notas del estudiante.",
    "tuition": "El costo de las clases en la universidad.",
}

months = ["january", "february", "march", "april", "may", "june", "july",
          "august", "september", "october", "november", "december"]

def get_letter():
    letter = input("Paste the letter here and press Enter: ")
    return letter

def explain_words(letter):
    print("\n--- Palabras importantes ---")
    found = False
    for word in glossary:
        if word in letter.lower():
            print("{}: {}".format(word.upper(), glossary[word]))
            found = True
    if not found:
        print("No se encontraron palabras especiales.")

def translate(letter):
    print("\n--- Carta en espanol ---")
    try:
        spanish = GoogleTranslator(source="en", target="es").translate(letter)
    except Exception:
        try:
            spanish = MyMemoryTranslator(source="english", target="spanish").translate(letter)
        except Exception:
            spanish = "No se pudo traducir ahora. Intente otra vez mas tarde."
    print(spanish)
    return spanish

def find_dates(letter):
    print("\n--- Fechas importantes ---")
    dates = []
    words = letter.lower().replace(",", "").replace(".", "").split()
    for i in range(len(words)):
        if words[i] in months and i + 1 < len(words):
            dates.append(words[i].title() + " " + words[i + 1])
    print(dates)
    return dates

def main():
    print("Welcome to ClaraEdu!")
    while True:
        choice = input("\n1 = read a letter, 2 = quit: ")
        if choice == "1":
            letter = get_letter()
            explain_words(letter)
            spanish = translate(letter)
            dates = find_dates(letter)
        elif choice == "2":
            print("Adios!")
            break
        else:
            print("Please type 1 or 2.")

if __name__ == "__main__":
    main()
    
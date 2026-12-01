def get_letter():
    letter = input("Paste the letter here and press Enter: ")
    return letter

def main():
    print("Welcome to ClaraEdu!")
    while True:
        choice = input("\n1 = read a letter, 2 = quit: ")
        if choice == "1":
            letter = get_letter()
            print(letter)
        elif choice == "2":
            print("Adios!")
            break
        else:
            print("Please type 1 or 2.")

if __name__ == "__main__":
    main()
    
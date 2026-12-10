from getpass import getpass
import csv
import secrets
# Loads data from a CSV file and handles file errors.
def load_data(filename):
    try:
        with open(filename, "r") as file:
            reader = csv.DictReader(file, strict=True)
            if filename == "weak_passwords.csv" and reader.fieldnames != ["password"]:
                print("Invalid password CSV header.")
                return []
            if filename == "words.csv" and reader.fieldnames != ["word"]:
                print("Invalid word CSV header.")
                return []
            return list(reader)
    except (OSError, csv.Error, UnicodeError):
        print ("unable to load the CSV file.")
        return []

weak_passwords = load_data("weak_passwords.csv")
# Word list for the future passphrase generator
words = load_data("words.csv")
if not weak_passwords or not words:
    print("Unable to continue because the required CSV files are missing or empty.")
    raise SystemExit

# Checks if the passphrase is at least 15 characters long.
def check_length(passphrase):
    return len(passphrase) >= 15
# Checks if the passphrase is on the common password list.
def check_common(passphrase):
    for item in weak_passwords:
        if passphrase.strip().lower() == item["password"]:
            return True
    return False
# Checks if more than half of the passphrase contains the same character.
def check_repeated(passphrase):
    for character in passphrase:
        if passphrase.count(character) > len(passphrase) / 2:
            return True
    return False
# Displays the results of each security check and provides coaching tips.
def show_results(passphrase):
    if check_length(passphrase):
        print("PASS: Your passphrase is long enough.")
    else:
        print("FAIL: Use at least 15 characters.")
        print("TIP: Try combining several unrelated words to make your passphrase longer.")
    if check_common(passphrase):
        print("FAIL: Your passphrase is too common.")
        print("TIP: Avoid commonly used passwords and choose something unique.")
    else:
        print("PASS: Your passphrase is not a common password.")
    if check_repeated(passphrase):
        print("FAIL: Your passphrase contains too many repeated characters.")
        print("TIP: Use different words instead of repeating the same character.")
    else:
        print("PASS: Your passphrase does not contain too many repeated characters.")
# Determines whether the passphrase is weak, fair, or strong.        
def strength_rating(passphrase):
    score = 0
    if check_length(passphrase):
        score += 1

    if not check_common(passphrase):
        score += 1

    if not check_repeated(passphrase):
        score += 1
    if check_common(passphrase):
        return "Weak"
    elif score == 3:
        return "Strong"
    elif score == 2:
        return "Fair"
    else:
        return "Weak"
# Asks the user for a word count and validates their input.    
def get_word_count():
    while True:
        try:
            count = int(input("How many words would you like? "))
            if 1 <= count <= 20:
                return count
            else:
                print("Please enter a number between 1 and 20.")
        except ValueError:
            print("Please enter a whole number.") 
            
# Generates a random practice passphrase using words from the CSV file.
def generate_passphrase(count):
    selected_words = []
    for i in range(count):
        word = secrets.choice(words)["word"]
        selected_words.append(word)
    passphrase = " ".join(selected_words)
    print("Practice passphrase idea:", passphrase)
# Answers plain-language questions about passphrase security.    
def answer_question(text):
    text = text.lower()
    if "strong" in text:
        print("A strong passphrase should be at least 15 characters long, avoid common passwords, and not contain too many repeated characters. Use the passphrase checker to test yours.")
    elif "long" in text or "length" in text:
        print("Longer passphrases are generally harder to guess or crack. Using several unrelated words can also make a passphrase easier to remember.")
    else:
        print("I can answer questions about passphrase strength and length. Try asking: Why is a long passphrase better?")
# Allows users to check practice passphrases and receive feedback.        
def practice_checker():
    while True:
        passphrase = getpass("Enter a practice passphrase or type back: ").strip()

        if passphrase.lower() == "back":
            break

        if passphrase == "":
            print("Please enter a practice passphrase.")
            continue

        show_results(passphrase) 
        print("Overall strength:", strength_rating(passphrase))
# Displays the main menu and handles the user's selection.        
def main_menu():
    while True:
        print("\nNelsonville Senior Center - Cyber Safety Workshop")
        print("1. Check a passphrase")
        print("2. Ask a question")
        print("3. Generate a practice passphrase")
        print("4. Quit")

        choice = input("Enter your choice: ").strip()
        if choice == "1":
            practice_checker()
        elif choice == "2":
            question = input("Ask a question: ")
            answer_question(question)

        elif choice == "3":
            count = get_word_count()
            generate_passphrase(count)

        elif choice == "4":
            print("Thank you for using the Passphrase Coach!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 4.")
main_menu() 
    
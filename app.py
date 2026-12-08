from getpass import getpass
import csv
def load_data(filename):
    try:
        with open(filename, "r") as file:
            reader = csv.DictReader(file)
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

def check_length(passphrase):
    return len(passphrase) >= 15
def check_common(passphrase):
    for item in weak_passwords:
        if passphrase.strip().lower() == item["password"]:
            return True
    return False
def check_repeated(passphrase):
    for character in passphrase:
        if passphrase.count(character) > len(passphrase) / 2:
            return True
    return False
def show_results(passphrase):
    if check_length(passphrase):
        print("PASS: Your passphrase is long enough.")
    else:
        print("FAIL: Use at least 15 characters.")
    if check_common(passphrase):
        print("FAIL: Your passphrase is too common.")
    else:
        print("PASS: Your passphrase is not a common password.")
    if check_repeated(passphrase):
        print("FAIL: Your passphrase contains too many repeated characters.")
    else:
        print("PASS: Your passphrase does not contain too many repeated characters.")
def answer_question(text):
    text = text.lower()
    if "strong" in text:
        print("A strong passphrase should be at least 15 characters long, avoid common passwords, and not contain too many repeated characters. Use the passphrase checker to test yours.")
    elif "long" in text or "length" in text:
        print("Longer passphrases are generally harder to guess or crack. Using several unrelated words can also make a passphrase easier to remember.")
    else:
        print("I can answer questions about passphrase strength and length. Try asking: Why is a long passphrase better?")
while True:
    passphrase = getpass("Enter a practice passphrase or type quit: ").strip()

    if passphrase.lower() == "quit":
        break

    if passphrase == "":
        print("Please enter a practice passphrase.")
        continue

    show_results(passphrase) 
    
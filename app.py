from getpass import getpass

  # Common weak passwords
weak_passwords = [
    {"password": "123456"},
    {"password": "admin"},
    {"password": "12345678"},
    {"password": "123456789"},
    {"password": "1234"},
    {"password": "12345"},
    {"password": "password"},
    {"password": "aa123456"},
    {"password": "pass@123"},
    {"password": "1234567890"},
    {"password": "admin123"},
    {"password": "123123"},
    {"password": "1234567"},
    {"password": "12345678910"},
    {"password": "111111"},
    {"password": "pass1111"},
    {"password": "pass@1234"},
    {"password": "pass@12345"},
    {"password": "admin@123"},
    {"password": "qwerty"},
    {"password": "abc123"},
    {"password": "1q2w3e4r"},
    {"password": "asdfgh"},
    {"password": "zxcvbnm"},
    {"password": "654321"},
    {"password": "iloveyou"},
    {"password": "letmein"},
    {"password": "football"},
    {"password": "monkey"},
    {"password": "dragon"},
    {"password": "sunshine"},
    {"password": "trustno1"},
    {"password": "welcome"},
    {"password": "login"},
    {"password": "master"},
    {"password": "shadow"},
    {"password": "access"},
    {"password": "flower"},
    {"password": "princess"},
    {"password": "baseball"},
    {"password": "1qaz2wsx"},
    {"password": "121212"},
    {"password": "555555"},
    {"password": "7777777"},
    {"password": "666666"},
    {"password": "password123"},
    {"password": "qwerty123"},
    {"password": "changeme"},
    {"password": "000000"},
    {"password": "aaaaaaaaaaaaaaa"}
]

# Word list for the future passphrase generator
words = [
    {"word": "mountain"},
    {"word": "ocean"},
    {"word": "forest"},
    {"word": "apple"},
    {"word": "thunder"},
    {"word": "river"},
    {"word": "sunset"},
    {"word": "cloud"},
    {"word": "garden"},
    {"word": "planet"},
    {"word": "rocket"},
    {"word": "tiger"},
    {"word": "eagle"},
    {"word": "pencil"},
    {"word": "window"},
    {"word": "coffee"},
    {"word": "orange"},
    {"word": "summer"},
    {"word": "winter"},
    {"word": "beach"},
    {"word": "island"},
    {"word": "bridge"},
    {"word": "silver"},
    {"word": "camera"},
    {"word": "basket"},
    {"word": "flower"},
    {"word": "candle"},
    {"word": "turtle"},
    {"word": "meadow"},
    {"word": "stone"} 
    ]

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
while True:
    passphrase = getpass("Enter a practice passphrase or type quit: ").strip()

    if passphrase.lower() == "quit":
        break

    if passphrase == "":
        print("Please enter a practice passphrase.")
        continue

    show_results(passphrase) 
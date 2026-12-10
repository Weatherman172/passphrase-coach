# Passphrase Coach User Guide

Nelsonville Senior Center - Cyber Safety Workshop

## What the Tool Does
The Passphrase Coach helps senior citizens practice creating stronger passwords. It checks passphrase strength, provides coaching tips, answers common password questions, and generates practice passphrase ideas. It does not save or display the passphrases users enter.

## How to Download and Run the Program

1. Visit the project's GitHub page and download the v1.0 release.
2. Right-click the downloaded ZIP file and select Extract All.
3. Open the extracted folder containing `app.py`.
4. Click the folder's address bar, type `cmd`, and press Enter.
5. Type `python app.py` and press Enter.

## How to Use the Menu
Enter a number from 1 to 4 to select an option.

### Option 1: Check a Passphrase
Enter a practice passphrase, such as password. The program will check its strength and provide suggestions for improvement. Your typing will not appear on the screen. Type back to return to the main menu.

### Option 2: Ask a Question
Enter a question about passphrase security. For example, ask "Why is a long passphrase better?" The program will provide an educational response.

### Option 3: Generate a Practice Passphrase
Enter a number between 1 and 20. The program will randomly select that number of words and combine them into a practice passphrase.

### Option 4: Quit
Select option 4 to exit the program.

## How to Update the Data Files
Open weak_passwords.csv or words.csv using Notepad. Add, change, or remove entries, keeping one entry per line and leaving the original header unchanged. Save the file and restart the program. Maintain at least 50 common weak passwords and never enter real account passwords into these files.

## Known Limitations
The program uses limited password and word lists and can only answer certain passphrase-related questions. It is an educational tool and cannot guarantee password security. Generated passphrases are intended for practice only.

## Troubleshooting
If the program does not start, verify that Python is installed and both CSV files are in the same folder as app.py. If a CSV file is damaged, restore it from the original download. If problems continue, contact technical support.
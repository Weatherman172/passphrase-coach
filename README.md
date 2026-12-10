# passphrase-coach
A Python passphrase coaching tool for a senior center cybersecurity workshop

## The Client and the Problem
The client is Nelsonville Senior Center. The problem is that many seniors use weak passwords that are easy to guess. My solution is a simple program that helps them practice creating strong passwords.The goal is to help seniors protect thier online accounts.

## Why It Matters
Passwords are one of the most important ways people can protect their online accounts. Weak passwords are dangerous because they make it easier for hackers to gain unauthorized access to personal information and accounts. According to NIST, passwords should be at least 15 characters long when used as the only form of authentication because longer passwords are generally harder to guess or crack. According to AARP, Americans reported losing $12.5 billion to fraud in 2024, with older adults experiencing the greatest financial losses. This is why cybersecurity education is important for senior citizens. Teaching them how to create stronger passwords can help them better protect their personal information, finances, and online accounts.

Sources:
- [NIST Digital Identity Guidelines](https://pages.nist.gov/800-63-4/sp800-63b.html)
- [AARP Fraud Report](https://www.aarp.org/money/scams-fraud/older-adults-ftc-fraud-report.html)

## What the Tool Does
The Passphrase Coach allows users to check practice passphrases, receive strength ratings, and get advice on how to improve weak passphrases. Users can also ask questions about password security and generate random practice passphrases. A numbered menu makes the program easy to navigate for people with little or no programming experience.

## About the Data
The program uses two CSV files. The weak_passwords.csv file contains 50 common weak passwords, and the words.csv file contains 30 words used to generate practice passphrases. These files allow the client to update the data without editing the Python code.

## How to Run

1. Install Python 3.
2. Download or clone this GitHub repository.
3. Open a terminal in the project folder.
4. Make sure app.py, weak_passwords.csv, and words.csv are in the same folder.
5. Run the following command:

```bash
python app.py
```

Choose an option from the main menu:

1. Check a practice passphrase and receive a strength rating.
2. Ask a question about password security.
3. Generate a random practice passphrase.
4. Quit the program.

Type back when using the passphrase checker to return to the main menu.

Only use practice passphrases. Do not enter real account passwords.

### Sample Run

Practice passphrase: password

```text
FAIL: Use at least 15 characters.
FAIL: Your passphrase is too common.
PASS: Your passphrase does not contain too many repeated characters.
```

## Test Results
| What I Typed | Expected Result | Actual Result | Pass or Fail ||---|---|---|---|
| password | Too short and too common | Too short and too common | Pass |
| PASSWORD | Too short and too common | Too short and too common | Pass |
| password with extra spaces | Too short and too common |Too short and too common | Pass |
| mountain river ocean | Pass all three checks |Pass all three checks | Pass |
| abc123xyz | Too short | Too short | Pass |
| aaaaaaaaaaaaaaa | Excessive repeated characters | Excessive repeated characters and too common | Pass |
| aaaaaaaaaaa1234 | Excessive repeated characters | Excessive repeated characters | Pass |
| abcdefghijklmno | Pass all three checks | Pass all three checks | Pass |
| Blank entry | Ask for a passphrase again | Asked for a passphrase again | Pass |
| quit | Exit the program | Program exited | Pass |

## Milestone 3 Test Results
| What I Typed | Expected Result | Actual Result | Pass or Fail ||---|---|---|---|
| Start program with both CSV files | Load data successfully | Both CSV files loaded | Pass |
| Missing CSV file | Display error without crashing | Error message displayed | Pass |
| Is my passphrase strong? | Explain passphrase strength | Strength requirements explained | Pass |
| Explain password length | Recognize partial match | Password length explained | Pass |
| Why are longer passwords better? | Handle plural wording | Benefits of longer passwords explained | Pass |
| What is the best year Corvette? | Display unsupported question message | Helpful message displayed | Pass |
| password | Weak rating | Weak | Pass |
| BlueRiver | Fair rating | Fair | Pass |
| mountain river ocean | Strong rating | Strong | Pass |
| Generate 4 words | Generate four random words | Four words generated | Pass |
| Generate 1 word | Accept minimum boundary | One word generated | Pass |
| Generate 20 words | Accept maximum boundary | Twenty words generated | Pass |
| four | Reject nonnumeric input | Asked for a whole number | Pass |
| -5 | Reject negative number | Asked for a valid number | Pass |
| 0 | Reject zero | Asked for a valid number | Pass |
| 21 | Reject number above maximum | Asked for a valid number | Pass |
| Menu choice 9 | Reject invalid choice | Invalid choice message displayed | Pass |
| Menu choice hello | Reject invalid text | Invalid choice message displayed | Pass |
| back | Return to main menu | Main menu displayed | Pass |
| Menu choice 4 | Exit program | Program exited successfully | Pass |

## Known Limitations
The program has a limited list of weak passwords and cannot recognize every predictable password pattern. Just because a password passes all three checks does not mean it is completely secure. 
- The program only recognizes certain keywords when answering questions.
- The common password list is limited to 50 passwords.
- The passphrase generator uses a small word list and is intended for practice only.
- A strong rating does not guarantee that a passphrase is secure.
## User Test

### Tasks
1. Check a practice passphrase and review its strength rating.
2. Ask a question about password length.
3. Generate a five-word practice passphrase.

### Results
I didn't have access to a classmate. I had my neighbor test the program after explaining its purpose. She was able to complete all three tasks successfully, and everything worked as expected.

### What Confused the User
She did not report any confusion or difficulty using the menu.

### Changes Made
No changes were needed based on her feedback.

## Service Learning Reflection
My Passphrase Coach project helps solve the problem of people using weak passwords that are easy for hackers to guess. Senior citizens can benefit from this program because they may not be familiar with current password security practices or know that their current passwords are not safe. The program helps users practice creating stronger passphrases, understand security risks, and learn how to better protect their online accounts. Senior centers and cybersecurity workshops could use this tool to educate their communities.

Developing this project taught me the importance of making technology simple and easy to understand for people with limited technical experience. I tried to keep my grandparents in mind while making it because I know how much they struggle with technology. This project connects to real-world cybersecurity work because protecting accounts, educating users, testing software, and identifying security weaknesses are important responsibilities in the cybersecurity field.
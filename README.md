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
The Passphrase Coach helps users practice creating stronger passwords by checking their length, whether they are commonly used, and whether they contain too many repeated characters. The program displays a pass or fail result for each check and hides what the user types for privacy. Users can continue testing practice passphrases until they type quit. The program does not save passwords, access real accounts, or guarantee that a password is completely secure.

## About the Data
I researched commonly used weak passwords using Wikipedia and Enzoic. My program contains a list of weak passwords and a separate list of sample words, both stored as lists of dictionaries in Python. No personal information or real account credentials are included in the data. I used AI assistance to format the data.


## How to Run
1. Make sure Python is installed on your computer.
2. Download or clone the Passphrase Coach repository from GitHub.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python app.py
```

6. Enter a practice passphrase. The characters will not appear on the screen for privacy.
7. Review the PASS or FAIL results.
8. Type quit to exit the program.

### Sample Run

Practice passphrase: password

```text
FAIL: Use at least 15 characters.
FAIL: Your passphrase is too common.
PASS: Your passphrase does not contain too many repeated characters.
```

## Test Results
| What I Typed | Expected Result | Actual Result | Pass or Fail |
|---|---|---|---|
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

## Known Limitations
The program has a limited list of weak passwords and cannot recognize every predictable password pattern. Just because a password passes all three checks does not mean it is completely secure.

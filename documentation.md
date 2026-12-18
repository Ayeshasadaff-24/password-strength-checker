\# Documentation: Password Strength Checker



\## 1. Objective

To build a lightweight cybersecurity utility that helps users understand what makes a password secure by analyzing its composition and providing real-time improvement tips.



\## 2. Requirements

\- Python 3.x

\- Built-in re (Regular Expression) module



\## 3. Methodology

The program accepts a password string from the user and evaluates it against five rules worth 1 point each:

1\. Length of at least 8 characters

2\. Presence of an uppercase letter (A-Z)

3\. Presence of a lowercase letter (a-z)

4\. Presence of a numeric digit (0-9)

5\. Presence of a special character (e.g., !, @, #, $, %)



Rating Scale:

\- 0-2 points: WEAK

\- 3-4 points: MEDIUM

\- 5 points: STRONG



\## 4. Testing Results

\- Input: abc123 -> Score: 2/5 (WEAK) - prompted to add length, uppercase, and special characters.

\- Input: Hello123 -> Score: 4/5 (MEDIUM) - prompted to add a special character.

\- Input: Hello@123 -> Score: 5/5 (STRONG) - met all security criteria.



\## 5. Conclusion

The Password Strength Checker successfully demonstrates basic input validation and regex-based security auditing in Python, serving as a foundational tool for cybersecurity awareness.


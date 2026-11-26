# Password Policy Analyzer

This is a small Python project I made during my Cyber Security Engineering course. It checks whether a simulated password meets a fictional password policy.

## What the program checks

The password must have:
- At least 15 characters.
- At least one uppercase letter.
- At least one lowercase letter.
- At least one digit.
- At least one special character from: `!@#$%^&*()-_+=?`

The program shows the result of each check, lists the missing requirements and displays COMPLIANT or NON-COMPLIANT.

## How to run it

You need Python 3. No extra packages are needed.

Open a terminal in the project folder and run:

```bash
python password_analyzer.py
```

Use `python3` instead if needed on your system.

Enter a fictional password when asked and press Enter. The characters are normally hidden because the program uses getpass().

## How it works

I used boolean variables to keep track of uppercase letters, lowercase letters, digits and special characters. They start as False.

A for-loop checks each character in the password. When it finds one of the required character types, it changes the matching variable to True.

Separate if-statements add missing requirements to a list called findings. I used separate checks because a password can fail more than one requirement.

The program then prints the findings and their count. If there are no findings, the result is COMPLIANT.

## Testing

I tested fictional passwords with different lengths and character types. I also tested empty input and passwords with exactly 14 and 15 characters.

| Test input | Expected findings | Expected result |
| --- | --- | --- |
| `abc` | Length, uppercase, digit and special character | NON-COMPLIANT |
| `abcdefghijklmnop` | Uppercase, digit and special character | NON-COMPLIANT |
| `ABCDEFGHIJKLMNOP` | Lowercase, digit and special character | NON-COMPLIANT |
| `ExampleTraining123` | Special character | NON-COMPLIANT |
| `exampletraining123!` | Uppercase | NON-COMPLIANT |
| `ExampleTraining1!` | None | COMPLIANT |
| `Abcdefghijkl1!` — 14 characters | Length | NON-COMPLIANT |
| `Abcdefghijklm1!` — 15 characters | None | COMPLIANT |
| Empty input | All five requirements | NON-COMPLIANT |

The results matched the expected findings.

I also temporarily changed the minimum length to 18. A 17-character example failed the length check, while an 18-character example with all required character types passed. Afterwards, I changed the minimum length back to 15.

## What I learned

In this project, I practiced:
- Variables and boolean values.
- For-loops and if-statements.
- Checking characters in a string.
- Adding findings to a list with append().
- Testing boundary values.
- Reading error messages and fixing indentation.

One issue I had was putting code inside the wrong block. Fixing this helped me understand why indentation matters in Python.

## Limitations

This program only checks the rules from the exercise. A password that passes can still be predictable, reused or exposed in a data breach.

It is a learning project and should only be used with fictional passwords. The program does not print the password, save it to a file or send it anywhere.

## AI assistance

I used AI to help me understand errors. I worked through the program step by step in VS Code and checked the results with test inputs.

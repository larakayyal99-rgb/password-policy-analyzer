# Password Policy Analyzer

A beginner Python security automation project developed during my Cyber Security Engineering studies. It checks a simulated password against a fictional policy and reports every unmet requirement.

## Features

- Hidden terminal input using `getpass` where supported.
- Checks length, uppercase, lowercase, digits and a defined set of special characters.
- Reports each check, the password length, all violations and their count.
- Displays `COMPLIANT` or `NON-COMPLIANT`.
- Uses only the Python standard library.
- Does not print the entered password, write it to a file or transmit it externally.

## Training policy

| Requirement | Rule |
| --- | --- |
| Length | At least 15 characters |
| Uppercase | At least one uppercase letter |
| Lowercase | At least one lowercase letter |
| Digit | At least one digit |
| Special character | At least one character from `!@#$%^&*()-_+=?` |

The character checks use Python's Unicode-aware `isupper()`, `islower()` and `isdigit()` methods. Characters outside the special-character set do not satisfy the special-character requirement; they are not otherwise rejected.

## Run

Requires Python 3. No additional packages are needed.

```bash
python password_analyzer.py
```

On macOS or Linux, use `python3` if required. Run in a terminal and enter a **fictional test password** when prompted. Input is normally hidden; some environments may warn or echo input when hidden input is unsupported.

## Example report

For the fictional input `abc`, the program reports:

```text
POLICY CHECK RESULTS
Password length: 3
Length requirement: False
Contains uppercase: False
Contains lowercase: True
Contains digit: False
Contains special character: False

Number of findings: 4
- Minimum length requirement not met
- Uppercase character missing
- Digit missing
- Required special character missing
Overall policy status: NON-COMPLIANT
```

## Program logic

1. Read a simulated password.
2. Initialize four boolean flags to `False`.
3. Use a `for` loop to examine each character and update the flags.
4. Compare the length with `MIN_LENGTH`.
5. Use independent `if` statements to collect all violations in `findings`.
6. Print the results and derive the overall status from the number of findings.

## Verification cases

These public examples are for testing only and must never be used as real passwords. The table documents the expected behavior and can be used to reproduce the checks.

| Simulated input | Expected missing requirements | Findings | Expected status |
| --- | --- | ---: | --- |
| `abc` | Length, uppercase, digit, special | 4 | NON-COMPLIANT |
| `abcdefghijklmnop` | Uppercase, digit, special | 3 | NON-COMPLIANT |
| `ABCDEFGHIJKLMNOP` | Lowercase, digit, special | 3 | NON-COMPLIANT |
| `ExampleTraining123` | Special | 1 | NON-COMPLIANT |
| `exampletraining123!` | Uppercase | 1 | NON-COMPLIANT |
| `ExampleTraining1!` | None | 0 | COMPLIANT |
| `Abcdefghijkl1!` (14 characters) | Length | 1 | NON-COMPLIANT |
| `Abcdefghijklm1!` (15 characters) | None | 0 | COMPLIANT |
| Empty input | All five requirements | 5 | NON-COMPLIANT |

The exercise also temporarily changes `MIN_LENGTH` to 18: `ExampleTraining1!` (17 characters) must fail only the length check, while `ExampleTraining12!` (18 characters) must pass all checks. Restore the value to 15 afterwards.

## What I practiced

- Variables, booleans, strings and lists.
- Character methods, membership checks and comparisons.
- Loops, independent conditions and indentation.
- Collecting findings with `append()`.
- Boundary testing, empty input and debugging.

## Limitations

This is an educational policy checker, not a password-strength estimator or production authentication tool. Passing these fictional rules does not establish that a password is secure. The program does not check predictability, reuse, breached passwords, password storage, MFA or login rate limits. The input remains in process memory while the program runs; secure memory erasure is not implemented.

## AI assistance

I used AI to explain Python concepts, help structure the script and review errors. I built and ran the program step by step in VS Code, corrected indentation and initialization issues, and compared outputs with expected results. This repository presents the project as a learning exercise.

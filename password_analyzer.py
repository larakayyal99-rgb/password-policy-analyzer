from getpass import getpass

# Define the fictional training policy.
MIN_LENGTH = 15
SPECIAL_CHARACTERS = "!@#$%^&*()-_+=?"

print("PASSWORD POLICY ANALYZER")
password = getpass("Enter a simulated password: ")

# Track which character types have been found.
has_uppercase = False
has_lowercase = False
has_digit = False
has_special = False

for character in password:
    if character.isupper():
        has_uppercase = True
    if character.islower():
        has_lowercase = True
    if character.isdigit():
        has_digit = True
    if character in SPECIAL_CHARACTERS:
        has_special = True

length_valid = len(password) >= MIN_LENGTH

# Independent checks collect every applicable violation.
findings = []
if not length_valid:
    findings.append("Minimum length requirement not met")
if not has_uppercase:
    findings.append("Uppercase character missing")
if not has_lowercase:
    findings.append("Lowercase character missing")
if not has_digit:
    findings.append("Digit missing")
if not has_special:
    findings.append("Required special character missing")

# Report check results without displaying the password.
print("\nPOLICY CHECK RESULTS")
print(f"Password length: {len(password)}")
print(f"Length requirement: {length_valid}")
print(f"Contains uppercase: {has_uppercase}")
print(f"Contains lowercase: {has_lowercase}")
print(f"Contains digit: {has_digit}")
print(f"Contains special character: {has_special}")
print(f"\nNumber of findings: {len(findings)}")
for finding in findings:
    print(f"- {finding}")

if len(findings) == 0:
    print("Overall policy status: COMPLIANT")
else:
    print("Overall policy status: NON-COMPLIANT")

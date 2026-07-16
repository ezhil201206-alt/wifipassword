from password_checker import check_strength
from entropy import entropy
from report import save

from colorama import Fore, init

init(autoreset=True)
print("="*50)
print(" Wi-Fi Password Security Auditor ")
print("="*50)

password = input("Enter Wi-Fi Password: ")

strength, score = check_strength(password)

e = entropy(password)

print()

print(Fore.GREEN + f"Strength : {strength}")
print(Fore.CYAN + f"Score : {score}/6")
print(Fore.YELLOW + f"Entropy : {e} bits")

if e < 40:
    print(Fore.RED + "Can be cracked quickly")

elif e < 60:
    print(Fore.YELLOW + "Moderately Secure")

else:
    print(Fore.GREEN + "Highly Secure")

print()

print("Recommendations")

if len(password) < 12:
    print("- Increase password length")

if not any(c.isupper() for c in password):
    print("- Add uppercase letters")

if not any(c.islower() for c in password):
    print("- Add lowercase letters")

if not any(c.isdigit() for c in password):
    print("- Add numbers")

if not any(not c.isalnum() for c in password):
    print("- Add special characters")

save(password, strength, e)

print("\nAudit report saved successfully.")
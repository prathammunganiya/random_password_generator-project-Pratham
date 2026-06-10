import secrets
import string
import math
import json
import os

FILENAME = "saved_passwords.json"

def load_history():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []

def save_history(history):
    with open(FILENAME, "w") as f:
        json.dump(history, f, indent=4)

def calculate_entropy(length, pool_size):
    if pool_size == 0:
        return 0
    return round(length * math.log2(pool_size), 2)

def get_strength_label(entropy):
    if entropy < 40:
        return "WEAK"
    elif entropy < 60:
        return "MODERATE"
    elif entropy < 80:
        return "STRONG"
    else:
        return "VERY STRONG"

def build_pool(use_upper, use_digits, use_symbols):
    pool = string.ascii_lowercase
    if use_upper:
        pool += string.ascii_uppercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += "!@#$%^&*"
    return pool

def guarantee_requirements(pool, use_upper, use_digits, use_symbols, length):
    required = []
    if use_upper:
        required.append(secrets.choice(string.ascii_uppercase))
    if use_digits:
        required.append(secrets.choice(string.digits))
    if use_symbols:
        required.append(secrets.choice("!@#$%^&*"))
    required.append(secrets.choice(string.ascii_lowercase))
    remaining = [secrets.choice(pool) for _ in range(length - len(required))]
    combined = required + remaining
    secrets.SystemRandom().shuffle(combined)
    return "".join(combined)

def generate_password():
    print("\n--- CONFIGURE YOUR PASSWORD ---")
    try:
        length = int(input("Password length (min 8, recommended 16): "))
        if length < 8:
            print("-> Minimum is 8. Setting to 8.")
            length = 8
        if length > 64:
            print("-> Maximum is 64. Setting to 64.")
            length = 64
    except ValueError:
        print("-> Invalid input. Using default length 16.")
        length = 16

    use_upper   = input("Include uppercase letters? (y/n): ").lower() == "y"
    use_digits  = input("Include numbers? (y/n): ").lower() == "y"
    use_symbols = input("Include symbols (!@#$%^&*)? (y/n): ").lower() == "y"

    pool = build_pool(use_upper, use_digits, use_symbols)
    password = guarantee_requirements(pool, use_upper, use_digits, use_symbols, length)
    entropy = calculate_entropy(length, len(pool))
    strength = get_strength_label(entropy)

    print(f"\n  Generated Password : {password}")
    print(f"  Length             : {length}")
    print(f"  Character Pool     : {len(pool)}")
    print(f"  Entropy            : {entropy} bits")
    print(f"  Strength           : {strength}")

    save = input("\nSave this password to history? (y/n): ").lower()
    if save == "y":
        label = input("Label it (e.g. 'Gmail', 'GitHub'): ").strip()
        history = load_history()
        history.append({
            "label": label,
            "password": password,
            "length": length,
            "strength": strength,
            "entropy": entropy
        })
        save_history(history)
        print("-> Password saved!")

def view_history():
    history = load_history()
    if not history:
        print("-> No saved passwords yet.")
        return
    print("\n SAVED PASSWORDS ")
    for i, p in enumerate(history, 1):
        print(f"  {i}. [{p['label']}]  {p['password']}  ({p['strength']})")

def delete_from_history():
    history = load_history()
    view_history()
    if not history:
        return
    try:
        num = int(input("Enter number to delete: "))
        removed = history.pop(num - 1)
        save_history(history)
        print(f"-> Deleted entry: [{removed['label']}]")
    except (IndexError, ValueError):
        print("-> Invalid number.")

def main():
    menu = {
        "1": ("Generate Password",    generate_password),
        "2": ("View Saved Passwords", view_history),
        "3": ("Delete Saved Entry",   delete_from_history),
        "4": ("Exit",                 None)
    }
    while True:
        print("\n PASSWORD GENERATOR ")
        for key, (label, _) in menu.items():
            print(f"  {key}. {label}")
        choice = input("Choose: ").strip()
        if choice == "4":
            print("Stay secure!")
            break
        elif choice in menu:
            menu[choice][1]()
        else:
            print("-> Invalid choice.")

if __name__ == "__main__":
    main()
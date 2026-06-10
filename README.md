# Project 3: Random Password Generator
**Industrial Training | DecodeLabs | Batch 2026**

## About
A cryptographically secure CLI Password Generator
built as part of the DecodeLabs industrial training
program. This project covers Library Integration,
String Manipulation, and real-world security concepts
based on NIST 2024 guidelines.

## Concept Covered
- Python standard library integration
- secrets module (cryptographic randomness)
- string module (ascii_letters, digits, punctuation)
- Entropy calculation: E = L x log2(R)
- NIST SP 800-63-4 password guidelines (2024)
- Memory-efficient string building with .join()
- IPO Model (Input, Process, Output)

## Why secrets and not random?
The standard random module uses Mersenne Twister,
a deterministic algorithm seeded by system time.
An attacker who knows the seed can predict the output.
The secrets module uses hardware-level OS noise,
making it truly unpredictable and secure.

## Features
- Custom password length (8 to 64 characters)
- Options: uppercase, digits, special symbols
- Guarantees at least one character from each
  selected category
- Entropy score in bits
- Strength label: WEAK / MODERATE / STRONG / VERY STRONG
- Save passwords with a label (Gmail, GitHub, etc.)
- View and delete saved password history

## Project Structure
    project3-password-generator/
        password_generator.py  -> main program
        saved_passwords.json   -> auto-created when you save
        README.md              -> project documentation
        .gitignore             -> files to ignore in git

## Sample Output
        PASSWORD GENERATOR 
      1. Generate Password
      2. View Saved Passwords
      3. Delete Saved Entry
      4. Exit

        CONFIGURE YOUR PASSWORD 
    Password length (min 8, recommended 16): 16
    Include uppercase letters? (y/n): y
    Include numbers? (y/n): y
    Include symbols? (y/n): y

    Generated Password : kR7@mX2!vP9#nQ4$
    Length             : 16
    Character Pool     : 72
    Entropy            : 101.42 bits
    Strength           : VERY STRONG

## Entropy Reference
    Below 40 bits   -> WEAK       (cracked in seconds)
    40 to 60 bits   -> MODERATE   (cracked in hours)
    60 to 80 bits   -> STRONG     (cracked in years)
    Above 80 bits   -> VERY STRONG (secure for millions of years)


## Tech Stack
- Python 3.6+
- Libraries: secrets, string, math, json, os (built-in only)
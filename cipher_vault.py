import math
import string
import time
import random

# LOADING ANIMATION
print("Loading CipherVault...")
time.sleep(1)
print("██████████ 100%")
time.sleep(0.5)

# VAULT STORAGE
vault = {}           # dictionary — main storage
history = []         # list — password generation history
categories_used = set()  # set — unique categories tracker

# FUNCTIONS

def get_strength(password):
    # Analyze password strength and return score and label
    score = 0
    length = len(password)

    # Length score
    if length >= 16:
        score += 40
    elif length >= 12:
        score += 30
    elif length >= 8:
        score += 20

    # Character variety
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    variety = sum([has_upper, has_lower, has_digit, has_symbol])
    score += variety * 10

    # Complexity bonus using math
    complexity = round(math.sqrt(pow(length, 2) + variety * 10), 2)
    bonus = math.floor(math.log(complexity + 1) * math.e)
    score += bonus
    score = min(round(score, 2), 100)

    # Strength label using conditional expression
    label = (
        "Very Strong" if score >= 85 else
        "Strong"      if score >= 70 else
        "Moderate"    if score >= 50 else
        "Weak"
    )

    return score, label


def mask_password(password):
    # Show first 3 and last 2 characters only
    if len(password) <= 5:
        return password
    return password[:3] + "*" * (len(password) - 5) + password[-2:]


# VAULT NAME — ask once before menu
print("\n============================")
print("   Welcome to CipherVault   ")
print("============================")

vault_name = input("\nEnter your vault name: ").strip()

while not vault_name.isalpha() or len(vault_name) == 0:
    print("Invalid name. Use letters only.")
    vault_name = input("Enter your vault name: ").strip()

print(f"✔ Vault Unlocked. Welcome, {vault_name.capitalize()}!")

# MAIN MENU LOOP
while True:
    print("\n============================")
    print("      CipherVault Menu      ")
    print("============================")
    print("1. Generate Password")
    print("2. View Vault")
    print("3. Search Vault")
    print("4. Analyze Password Strength")
    print("5. Vault Statistics")
    print("6. View History")
    print("7. Clear History")
    print("8. Exit")

    option = input("\nChoose (1-8): ").strip()

    # ─── OPTION 1 — GENERATE PASSWORD ──────────────────────
    if option == "1":
        print("\n============================")
        print("     Password Generator     ")
        print("============================")

        # Validate password length
        length_input = input("Enter password length (8-32): ").strip()

        if not length_input.isdigit():
            print("[ERROR] Enter a valid number.")
            continue

        password_length = int(length_input)

        if password_length < 8 or password_length > 32:
            print("[ERROR] Length must be between 8 and 32.")
            continue

        letter_setup  = input("Include letters? (yes/no): ").strip().lower()
        digit_setup   = input("Include digits? (yes/no): ").strip().lower()
        symbol_setup  = input("Include symbols? (yes/no): ").strip().lower()

        valid_categories = ["SOCIAL", "BANKING", "WORK", "GAMING"]
        category_input = input("Enter category (Social/Banking/Work/Gaming): ").strip().upper()

        if category_input not in valid_categories:
            print("[ERROR] Invalid category. Choose Social, Banking, Work, or Gaming.")
            continue

        label_input = input("Enter a label for this password: ").strip().capitalize()

        # Build character pool
        characters = ""

        if letter_setup == "yes":
            characters += string.ascii_letters

        if digit_setup == "yes":
            characters += string.digits

        if symbol_setup == "yes":
            characters += string.punctuation

        if not characters:
            print("[ERROR] You must select at least one character type.")
            continue

        # Generate password
        password_list = list(random.choices(characters, k=password_length))
        random.shuffle(password_list)
        generated_password = "".join(password_list)

        print("\nGenerating password...")
        for i in range(10):
            print("█", end="", flush=True)
            time.sleep(0.05)
        print(" Done!\n")

        # Get strength
        strength_score, strength_label = get_strength(generated_password)

        # Save to vault
        if category_input not in vault:
            vault[category_input] = []

        vault[category_input].append({
            "label": label_input,
            "password": generated_password,
            "score": strength_score
        })

        # Save to history
        history.append((label_input, category_input, generated_password, strength_score))

        # Add to categories set
        categories_used.add(category_input)

        print(f"Generated Password : {generated_password}")
        print(f"Category           : {category_input.capitalize()}")
        print(f"Label              : {label_input}")
        print(f"Length             : {password_length}")
        print(f"Strength Score     : {strength_score:.2f}")
        print(f"Strength Level     : {strength_label}")
        print("\n✔ Password saved to vault!")

    # ─── OPTION 2 — VIEW VAULT ─────────────────────────────
    elif option == "2":
        print("\n============================")
        print("         Your Vault         ")
        print("============================")

        if not vault:
            print("Your vault is empty.")
            continue

        print(f"{'Category':<12} {'Label':<20} {'Password':<25} {'Score':<8}")
        print("-" * 70)

        for category, entries in vault.items():
            for entry in entries:
                masked = mask_password(entry["password"])
                print(f"{category.capitalize():<12} {entry['label']:<20} {masked:<25} {entry['score']:<8.2f}")

        print("-" * 70)
        print(f"Total Passwords: {sum(len(v) for v in vault.values())}")

        reveal = input("\nReveal a password? (yes/no): ").strip().lower()

        if reveal == "yes":
            label_search = input("Enter label to reveal: ").strip().capitalize()
            found = False

            for category, entries in vault.items():
                for entry in entries:
                    if entry["label"] == label_search:
                        print(f"\nLabel    : {entry['label']}")
                        print(f"Category : {category.capitalize()}")
                        print(f"Password : {entry['password']}")
                        found = True

            if not found:
                print("Label not found in vault.")

    # ─── OPTION 3 — SEARCH VAULT ───────────────────────────
    elif option == "3":
        print("\n============================")
        print("        Search Vault        ")
        print("============================")

        keyword = input("Enter search keyword: ").strip().lower()
        results = []

        for category, entries in vault.items():
            for entry in entries:
                if keyword in category.lower() or keyword in entry["label"].lower():
                    results.append((category, entry))

        if not results:
            print(f"No results found for '{keyword}'.")
        else:
            print(f"\nResults for '{keyword}':")
            print("-" * 40)
            for idx, (category, entry) in enumerate(results, 1):
                masked = mask_password(entry["password"])
                print(f"{idx}. {category.capitalize()} - {entry['label']:<20} : {masked}")
            print(f"\n{len(results)} result(s) found.")

    # ─── OPTION 4 — ANALYZE PASSWORD ───────────────────────
    elif option == "4":
        print("\n============================")
        print("     Strength Analyzer      ")
        print("============================")

        password_input = input("Enter password to analyze: ").strip()

        if len(password_input) == 0:
            print("[ERROR] Password cannot be empty.")
            continue

        length     = len(password_input)
        upper      = sum(1 for c in password_input if c.isupper())
        lower      = sum(1 for c in password_input if c.islower())
        digits     = sum(1 for c in password_input if c.isdigit())
        symbols    = sum(1 for c in password_input if c in string.punctuation)
        variety    = sum([upper > 0, lower > 0, digits > 0, symbols > 0])

        score, label = get_strength(password_input)

        print(f"\nAnalysis Results")
        print("-" * 30)
        print(f"Length             : {length}")
        print(f"Uppercase Letters  : {upper}")
        print(f"Lowercase Letters  : {lower}")
        print(f"Digits             : {digits}")
        print(f"Symbols            : {symbols}")
        print(f"Variety Score      : {variety} / 4 types")
        print(f"\nStrength Score     : {score:.2f}")
        print(f"Strength Level     : {label}")

        print("\nSuggestions:")
        if length < 16:
            print("- Increase length to 16+ for stronger security")
        if symbols == 0:
            print("- Add symbols for extra strength")
        if digits == 0:
            print("- Add digits to improve variety")
        if upper == 0 or lower == 0:
            print("- Mix uppercase and lowercase letters")

    # ─── OPTION 5 — VAULT STATISTICS ───────────────────────
    elif option == "5":
        print("\n============================")
        print("      Vault Statistics      ")
        print("============================")

        if not vault:
            print("Your vault is empty.")
            continue

        all_passwords = []
        all_scores = []

        for category, entries in vault.items():
            for entry in entries:
                all_passwords.append(entry["password"])
                all_scores.append(entry["score"])

        total = len(all_passwords)
        avg_length = round(sum(len(p) for p in all_passwords) / total, 2)
        longest = max(len(p) for p in all_passwords)
        shortest = min(len(p) for p in all_passwords)
        best_score = max(all_scores)
        worst_score = min(all_scores)

        strongest_entry = None
        weakest_entry = None

        for category, entries in vault.items():
            for entry in entries:
                if entry["score"] == best_score:
                    strongest_entry = entry["password"]
                if entry["score"] == worst_score:
                    weakest_entry = entry["password"]

        print(f"Vault Owner         : {vault_name.capitalize()}")
        print(f"Total Passwords     : {total}")
        print(f"Categories Used     : {len(categories_used)}")
        print(f"Unique Categories   : {categories_used}")
        print(f"\nAverage Length      : {avg_length}")
        print(f"Longest Password    : {longest} characters")
        print(f"Shortest Password   : {shortest} characters")
        print(f"\nStrongest Password  : {mask_password(strongest_entry)}  (Score: {best_score:.2f})")
        print(f"Weakest Password    : {mask_password(weakest_entry)}  (Score: {worst_score:.2f})")

    # ─── OPTION 6 — VIEW HISTORY ───────────────────────────
    elif option == "6":
        print("\n============================")
        print("      Password History      ")
        print("============================")

        if not history:
            print("No history yet.")
            continue

        display_history = list(history)
        display_history.reverse()

        print(f"{'#':<4} {'Label':<20} {'Category':<12} {'Score':<10}")
        print("-" * 50)

        for idx, (label, category, password, score) in enumerate(display_history, 1):
            print(f"{idx:<4} {label:<20} {category.capitalize():<12} {score:<10.2f}")

        print("-" * 50)
        print(f"Total Entries: {len(history)}")

    # ─── OPTION 7 — CLEAR HISTORY ──────────────────────────
    elif option == "7":
        confirm = input("Are you sure you want to clear history? (yes/no): ").strip().lower()

        if confirm == "yes":
            history.clear()
            print("✔ History cleared.")
        else:
            print("Cancelled.")

    # ─── OPTION 8 — EXIT ───────────────────────────────────
    elif option == "8":
        total_created = len(history)
        total_vault = sum(len(v) for v in vault.values())

        best_password = None
        best_score_exit = 0

        for category, entries in vault.items():
            for entry in entries:
                if entry["score"] > best_score_exit:
                    best_score_exit = entry["score"]
                    best_password = entry["password"]

        print("\n============================")
        print("      Session Summary       ")
        print("============================")
        print(f"Vault Owner        : {vault_name.capitalize()}")
        print(f"Passwords Created  : {total_created}")
        print(f"Vault Total        : {total_vault}")
        print(f"Categories         : {len(categories_used)}")

        if best_password is not None:
            print(f"Strongest Created  : {mask_password(best_password)}")

        print(f"\n  Vault locked. Goodbye, {vault_name.capitalize()}.")
        print("============================\n")
        break

    else:
        print("[ERROR] Invalid option. Choose between 1 and 8.")
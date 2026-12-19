# Name: Aishwarya Sharma
# Roll Number: RU-25-10122
# Unit: 1
# Question Number: 1.2

def analyze_text(paragraph):
    words = paragraph.split()
    sentences = [s for s in paragraph.replace("!", ".").replace("?", ".").split(".") if s.strip()]

    upper = lower = digits = special = spaces = 0
    for char in paragraph:
        if char.isupper():
            upper += 1
        elif char.islower():
            lower += 1
        elif char.isdigit():
            digits += 1
        elif char.isspace():
            spaces += 1
        else:
            special += 1

    palindrome_words = [word for word in words
                        if len(word) > 1 and word.isalpha()
                        and word.lower() == word.lower()[::-1]]
    reversed_words = [word[::-1] for word in words]

    print("\n--- TEXT FORENSICS REPORT ---")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    print("Uppercase:", upper)
    print("Lowercase:", lower)
    print("Digits:", digits)
    print("Special symbols:", special)
    print("Spaces:", spaces)
    print("Palindrome words:", palindrome_words or "None")
    print("Reversed words:", reversed_words)

    # Mask email addresses and phone-like digit sequences in the preview.
    masked = paragraph
    import re
    masked = re.sub(r'([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})',
                    r'\1***\2', masked)
    masked = re.sub(r'\b(\d{2})\d+(\d{2})\b', r'\1******\2', masked)
    print("Masked preview:", masked)


def check_password(password):
    rules = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password)
                                            and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "Contains no spaces": not any(c.isspace() for c in password)
    }
    print("\n--- PASSWORD POLICY REPORT ---")
    for rule, passed in rules.items():
        print(f"{rule}: {'PASS' if passed else 'FAIL'}")
    score = sum(rules.values())
    print(f"Strength score: {score}/5")
    if score == 5:
        print("Strength: Strong")
    elif score >= 3:
        print("Strength: Moderate")
    else:
        print("Strength: Weak")


def main():
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter a candidate password: ")
    analyze_text(paragraph)
    check_password(password)


if __name__ == "__main__":
    main()

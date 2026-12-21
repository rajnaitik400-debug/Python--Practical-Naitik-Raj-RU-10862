# Name: Naitik Raj
# ERP / Roll Number: RU-25-10862
# Unit: 1
# Question: 1.2

import re
text = input("Enter a paragraph: ")
password = input("Enter candidate password: ")

words = re.findall(r"\\b\\w+\\b", text)
sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
print("\\n--- Text Report ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in text))
print("Spaces:", sum(c.isspace() for c in text))
pal = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
print("Palindrome words:", pal)
print("Reversed words:", [w[::-1] for w in words])
print("Masked preview:", text[:3] + "*" * max(0, len(text)-6) + text[-3:] if len(text) > 6 else "*" * len(text))

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]
print("\\nPassword rules:", rules)
print("Strength score:", sum(rules), "/ 5")

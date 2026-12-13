import random

quotes = [
    ("Success is not final, failure is not fatal: it is the courage to continue that counts.", "Winston Churchill"),
    ("The best way to predict the future is to create it.", "Peter Drucker"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("Do what you can, with what you have, where you are.", "Theodore Roosevelt"),
    ("It always seems impossible until it's done.", "Nelson Mandela"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("The journey of a thousand miles begins with one step.", "Lao Tzu"),
    ("Opportunities don't happen. You create them.", "Chris Grosser"),
    ("Act as if what you do makes a difference. It does.", "William James"),
    ("Quality is not an act, it is a habit.", "Aristotle")
]

quote, author = random.choice(quotes)

print("\n✨ Inspirational Quote ✨\n")
print(f'"{quote}"')
print(f"— {author}\n")

# No third-party dependencies required
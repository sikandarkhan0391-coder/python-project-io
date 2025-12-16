# console_quiz_with_login.py

# Hardcoded users (for simplicity)
users = {
    "user1": "pass1",
    "user2": "pass2"
}


# --------- Login Function ----------
def login():
    print("Welcome to Python Quiz!")
    print("Please login to continue.\n")

    attempts = 3
    while attempts > 0:
        username = input("Username: ")
        password = input("Password: ")
        if username in users and users[username] == password:
            print(f"\nLogin successful! Welcome, {username}.\n")
            return True
        else:
            attempts -= 1
            print(f"Invalid credentials! Attempts left: {attempts}\n")
    print("Login failed! Exiting...")
    return False


# --------- Quiz Questions ----------
questions = [
    {
        "question": "Python kis type ki language hai?",
        "options": ["Compiled", "Interpreted", "Assembly", "Machine"],
        "answer": "Interpreted"
    },
    {
        "question": "Python me comment kaise likhte hain?",
        "options": ["// comment", "# comment", "/* comment */", "<!-- comment -->"],
        "answer": "# comment"
    },
    {
        "question": "Python ka creator kaun hai?",
        "options": ["Guido van Rossum", "Dennis Ritchie", "Bjarne Stroustrup", "James Gosling"],
        "answer": "Guido van Rossum"
    },
    {
        "question": "Python me list ko kaun si bracket me likhte hain?",
        "options": ["{}", "()", "[]", "<>"],
        "answer": "[]"
    }
]


# --------- Quiz Function ----------
def start_quiz():
    score = 0
    for idx, q in enumerate(questions):
        print(f"Q{idx + 1}: {q['question']}")
        for i, option in enumerate(q['options'], start=1):
            print(f"{i}. {option}")

        while True:
            try:
                choice = int(input("Select your answer (1-4): "))
                if choice < 1 or choice > 4:
                    raise ValueError
                break
            except ValueError:
                print("Invalid input! Enter a number between 1-4.")

        if q['options'][choice - 1] == q['answer']:
            score += 1
        print()

    print(f"Your final score is: {score} / {len(questions)}")
    print("Thank you for playing!")


# --------- Main ----------
if login():
    start_quiz()


import json
import random
from datetime import datetime

DEFAULT_QUESTIONS = [
  {"text": "Which keyword defines a function in Python?", "category": "Python", "options": {"A": "func", "B": "def", "C": "function", "D": "lambda"}, "answer": "B"},
  {"text": "What does len() return?", "category": "Python", "options": {"A": "2", "B": "3", "C": "4", "D": "Error"}, "answer": "B"},
  {"text": "Which data type is immutable?", "category": "Python", "options": {"A": "list", "B": "dict", "C": "tuple", "D": "set"}, "answer": "C"},
  {"text": "Which function prints text on the screen?", "category": "Python", "options": {"A": "show()", "B": "print()", "C": "echo()", "D": "write()"}, "answer": "B"},
  {"text": "Which symbol starts a comment in Python?", "category": "Python", "options": {"A": "//", "B": "/*", "C": "#", "D": "--"}, "answer": "C"},
  {"text": "What does range(3) produce?", "category": "Python", "options": {"A": "1, 2, 3", "B": "0, 1, 2", "C": "0, 1, 2, 3", "D": "1, 2"}, "answer": "B"},
  {"text": "Which method adds an item to the end of a list?", "category": "Python", "options": {"A": "add()", "B": "append()", "C": "insert_end()", "D": "push()"}, "answer": "B"},
  {"text": "What is the result of 10 + 5 * 2 ?", "category": "Python", "options": {"A": "30", "B": "20", "C": "25", "D": "15"}, "answer": "B"},
  {"text": "Which keyword is used to handle errors?", "category": "Python", "options": {"A": "catch", "B": "except", "C": "error", "D": "handle"}, "answer": "B"},
  {"text": "What does input() always return?", "category": "Python", "options": {"A": "An int", "B": "A float", "C": "A string", "D": "A list"}, "answer": "C"},
  {"text": "Which mode opens a file for writing (overwrites it)?", "category": "Python", "options": {"A": "'r'", "B": "'w'", "C": "'a'", "D": "'x+'"}, "answer": "B"},
  {"text": "What is the index of the first item in a list?", "category": "Python", "options": {"A": "0", "B": "1", "C": "-1", "D": "First"}, "answer": "A"},
  {"text": "What is the output of 'Hi' * 3 ?", "category": "Python", "options": {"A": "Hi3", "B": "HiHiHi", "C": "Error", "D": "Hi Hi Hi"}, "answer": "B"},
  {"text": "Which operator checks if two values are equal?", "category": "Python", "options": {"A": "=", "B": "==", "C": "!=", "D": "=>"}, "answer": "B"},
  {"text": "Which keyword repeats code while a condition is True?", "category": "Python", "options": {"A": "loop", "B": "repeat", "C": "while", "D": "until"}, "answer": "C"},
  {"text": "What is the capital of Egypt?", "category": "General", "options": {"A": "Alexandria", "B": "Cairo", "C": "Giza", "D": "Luxor"}, "answer": "B"},
  {"text": "How many days are in a leap year?", "category": "General", "options": {"A": "365", "B": "364", "C": "366", "D": "367"}, "answer": "C"},
  {"text": "Which company created the Windows operating system?", "category": "General", "options": {"A": "Apple", "B": "Google", "C": "Microsoft", "D": "IBM"}, "answer": "C"},
  {"text": "What is the largest planet in our solar system?", "category": "General", "options": {"A": "Earth", "B": "Saturn", "C": "Jupiter", "D": "Neptune"}, "answer": "C"},
  {"text": "What does CPU stand for?", "category": "General", "options": {"A": "Central Processing Unit", "B": "Computer Power Unit", "C": "Core Program Utility", "D": "Central Program Update"}, "answer": "A"}
]

DEFAULT_SCORES = [
  {"name": "Omar", "score": 5, "total": 5, "date": "2026-11-23"},
  {"name": "Sara", "score": 4, "total": 5, "date": "2026-11-24"},
  {"name": "Nour", "score": 3, "total": 5, "date": "2026-11-24"}
]

class Question:
    def __init__(self, text, category, options, answer):
        self.text = text
        self.category = category
        self.options = options
        self.answer = answer.upper()

    def check(self, user_answer):
        return user_answer.upper() == self.answer

class Quiz:
    def __init__(self, player_name, questions):
        self.player_name = player_name
        self.questions = questions
        self.score = 0

    def get_grade(self):
        percentage = (self.score / len(self.questions)) * 100
        if percentage >= 90:
            return "Excellent"
        elif percentage >= 75:
            return "Very Good"
        elif percentage >= 50:
            return "Good"
        else:
            return "Needs Review"

    def run(self):
        for index, q in enumerate(self.questions, start=1):
            print(f"\nQ{index}/{len(self.questions)}: {q.text}")
            for key, val in q.options.items():
                print(f"  {key}) {val}")

            while True:
                ans = input("Your answer: ").strip().upper()
                if ans in ["A", "B", "C", "D"]:
                    break
                print("Invalid choice. Please type A, B, C or D.")

            if q.check(ans):
                print("Correct! +1")
                self.score += 1
            else:
                print(f"Wrong. Correct answer: {q.answer}")

        percentage = int((self.score / len(self.questions)) * 100)
        print("\n--- Result ---")
        print(f"{self.player_name}: {self.score}/{len(self.questions)} ({percentage}%) | Grade: {self.get_grade()}")
        return self.score

def load_questions(filename="questions.json"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            return [Question(q["text"], q["category"], q["options"], q["answer"]) for q in data]
    except (FileNotFoundError, json.JSONDecodeError):
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(DEFAULT_QUESTIONS, file, indent=2)
        return [Question(q["text"], q["category"], q["options"], q["answer"]) for q in DEFAULT_QUESTIONS]

def add_new_question(filename="questions.json"):
    print("\n--- Add a New Question ---")
    text = input("Question text: ").strip()
    category = input("Category (Python / General): ").strip().capitalize()
    options = {
        "A": input("Option A: ").strip(),
        "B": input("Option B: ").strip(),
        "C": input("Option C: ").strip(),
        "D": input("Option D: ").strip()
    }
    while True:
        answer = input("Correct answer (A, B, C, or D): ").strip().upper()
        if answer in ["A", "B", "C", "D"]:
            break
        print("Please enter A, B, C, or D.")

    new_q = {"text": text, "category": category, "options": options, "answer": answer}
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        data = list(DEFAULT_QUESTIONS)

    data.append(new_q)
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)
    print("Question saved successfully!")

def save_and_show_leaderboard(name, score, total, filename="scores.json"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            scores = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        scores = list(DEFAULT_SCORES)

    today = datetime.now().strftime("%Y-%m-%d")
    scores.append({"name": name, "score": score, "total": total, "date": today})

    top_scores = sorted(scores, key=lambda x: (x["score"] / x["total"]), reverse=True)[:5]

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(scores, file, indent=2)

    print("\n--- Leaderboard (Top 5) ---")
    for rank, entry in enumerate(top_scores, start=1):
        print(f"{rank}. {entry['name']:<10} {entry['score']}/{entry['total']}   ({entry['date']})")

def main():
    print("===== Python Quiz Master =====")
    while True:
        print("\n1) Start Quiz   2) Add New Question   3) Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            all_questions = load_questions()
            player_name = input("Player name: ").strip() or "Player"
            
            while True:
                category = input("Category (Python / General): ").strip().capitalize()
                filtered = [q for q in all_questions if q.category.capitalize() == category]
                if filtered:
                    break
                print("Invalid category. Try 'Python' or 'General'.")

            while True:
                try:
                    num = int(input(f"How many questions? (1-{len(filtered)}): "))
                    if 1 <= num <= len(filtered):
                        break
                    print(f"Please enter a number between 1 and {len(filtered)}.")
                except ValueError:
                    print("Please enter a valid number.")

            selected_questions = random.sample(filtered, num)
            quiz = Quiz(player_name, selected_questions)
            final_score = quiz.run()
            save_and_show_leaderboard(player_name, final_score, num)

        elif choice == "2":
            add_new_question()

        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")

if __name__ == "__main__":
    main()

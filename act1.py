import random

class MathAITutor:
    def __init__(self):
        self.score = 0

    def ask_question(self):
        ops = ['+', '-', '*', '/']
        op = random.choice(ops)
        a = random.randint(1, 20)
        b = random.randint(1, 20)
        if op == '/':
            a = a * b  # ensure integer division
        question = f"{a} {op} {b}"
        answer = eval(question)
        return question, answer

    def start(self):
        print("Welcome to Math AI Tutor!")
        for i in range(5):
            q, ans = self.ask_question()
            user = input(f"Question {i+1}: What is {q}? ")
            try:
                user_ans = float(user)
                if abs(user_ans - ans) < 1e-2:
                    print("Correct!")
                    self.score += 1
                else:
                    print(f"Incorrect. The answer is {ans}")
            except ValueError:
                print("Please enter a valid number.")
        print(f"Your score: {self.score}/5")

if __name__ == "__main__":
    tutor = MathAITutor()
    tutor.start()
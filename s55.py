import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Base Class
class Quiz:
    def __init__(self, username):
        self.username = username
        self.questions = []
        self.answers = []
        self.user_answers = []
        self.score = 0

    def load_questions(self, filename):
        try:
            with open(filename, 'r') as file:
                data = json.load(file)
                for item in data:
                    self.questions.append(item['question'])
                    self.answers.append(item['answer'])
        except Exception as e:
            print("Error loading questions:", e)

    def conduct_quiz(self):
        print(f"\n--- Welcome {self.username} ---")
        print("--- Quiz Started ---\n")

        for i in range(len(self.questions)):
            try:
                print(f"Q{i+1}: {self.questions[i]}")
                ans = input("Your Answer: ")

                if ans.strip() == "":
                    raise ValueError("Empty answer not allowed!")

                self.user_answers.append(ans)

                if ans.lower() == self.answers[i].lower():
                    self.score += 1

            except ValueError as e:
                print("Exception:", e)
                self.user_answers.append("")

    def save_result(self, filename):
        try:
            result = {
                "name": self.username,
                "score": self.score,
                "total": len(self.questions)
            }

            # Append mode (multiple students)
            try:
                with open(filename, 'r') as file:
                    data = json.load(file)
            except:
                data = []

            data.append(result)

            with open(filename, 'w') as file:
                json.dump(data, file, indent=4)

        except Exception as e:
            print("Error saving results:", e)


# Derived Class
class PerformanceAnalytics(Quiz):
    def __init__(self, username):
        super().__init__(username)

    def analyze(self, filename):
        total = len(self.questions)
        percentage = (self.score / total) * 100

        print("\n--- Your Performance ---")
        print(f"Score: {self.score}/{total}")
        print(f"Percentage: {percentage:.2f}%")

        # Grade
        if percentage >= 80:
            grade = "A"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 40:
            grade = "C"
        else:
            grade = "Fail"

        print("Grade:", grade)

        # Load all students data
        try:
            with open(filename, 'r') as file:
                data = json.load(file)
        except:
            print("No previous data found.")
            return

        # Pandas DataFrame
        df = pd.DataFrame(data)
        print("\nAll Students Data:\n", df)

        # NumPy analysis
        scores = np.array(df['score'])
        avg_score = np.mean(scores)
        max_score = np.max(scores)

        print(f"\nClass Average: {avg_score:.2f}")
        print(f"Highest Score: {max_score}")

        # Matplotlib graph
        plt.plot(df['name'], df['score'], marker='o')
        plt.title("Students Performance")
        plt.xlabel("Students")
        plt.ylabel("Scores")
        plt.xticks(rotation=30)
        plt.show()


# Main Program
def main():
    name = input("Enter your name: ")

    quiz = PerformanceAnalytics(name)

    quiz.load_questions("questions.json")
    quiz.conduct_quiz()
    quiz.save_result("results.json")
    quiz.analyze("results.json")


if __name__ == "__main__":
      main()






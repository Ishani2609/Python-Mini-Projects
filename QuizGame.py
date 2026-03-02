class Question:
    def __init__(self, text, choices, answer):
        self.text = text
        self.choices = choices
        self.answer = answer

    def check_answer(self, guess):
        return guess.upper() == self.answer.upper()

class QuizBrain:
    def __init__(self, question_list):
        self.question_number = 0
        self.score = 0
        self.question_list = question_list
        self.current_score = 0

    def still_has_questions(self):
        return self.question_number < len(self.question_list)

    def next_question(self):
        current_question = self.question_list[self.question_number]
        print(f"Q.{self.question_number + 1}: {current_question.text}")
        for i, choice in enumerate(current_question.choices):
            print(f"{i+1}. {choice}")
        
        guess = input("Your answer (letter): ").upper()
        self.check_answer(guess, current_question)
        self.question_number += 1

    def check_answer(self, guess, question):
        if question.check_answer(guess):
            print("Correct!")
            self.score += 1
        else:
            print("Wrong!")
        print(f"Your current score is: {self.score}/{self.question_number}\n")

class QuizGame:
    def __init__(self):
        self.questions = [
            Question("Who created Python?", ["A. Guido van Rossum", "B. Elon Musk", "C. Bill Gates", "D. Mark Zuckerburg"], "A"),
            Question("What year was Python created?", ["A. 1989", "B. 1991", "C. 2000", "D. 2016"], "B"),
            Question("Python is tributed to which comedy group?", ["A. Lonely Island", "B. Smosh", "C. Monty Python", "D. SNL"], "C"),
            Question("Is the Earth round?", ["A. True", "B. False", "C. sometimes", "D. What's Earth?"], "A")
        ]
        self.quiz_brain = QuizBrain(self.questions)

    def play(self):
        print("Welcome to the CyberTodd Quiz Game!")
        while self.quiz_brain.still_has_questions():
            self.quiz_brain.next_question()
        
        print("Quiz completed!")
        print(f"Final score: {self.quiz_brain.score}/{len(self.quiz_brain.question_list)}")

# Run the game
if __name__ == "__main__":
    game = QuizGame()
    game.play()

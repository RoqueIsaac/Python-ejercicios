from question_model import Question
from quiz_brain import QuizBrain
import data as dt
from ui import QuizInterface

var = True
while var:

    question_data = dt.question_data()
    question_bank = []
    for question in question_data:
        question_text = question["question"]
        question_answer = question["correct_answer"]
        question_category = question["category"].split(":")[-1] #list last element
        new_question = Question(question_text, question_answer, question_category)
        #a list of objects type Questions is created
        question_bank.append(new_question)


    quiz     = QuizBrain(question_bank)
    quizz_ui = QuizInterface(quiz)
    if not quizz_ui.new_game:
        var = False

# while quiz.still_has_questions():
#     quiz.next_question()

print("You've completed the quiz")
print(f"Your final score was: {quiz.score}/{quiz.question_number}")



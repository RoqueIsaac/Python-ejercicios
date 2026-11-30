import tkinter as tk
from quiz_brain import QuizBrain
from tkinter import messagebox

THEME_COLOR = "#375362"

class QuizInterface:
    def __init__(self, quiz_brain: QuizBrain):
        self.new_game = True   #var para controlar el loop de continuar con otro juego/quizz
        self.quiz = quiz_brain
        self.window = tk.Tk()
        self.window.title("Quizzler")
        self.window.configure(background=THEME_COLOR, pady=20, padx=20)

        #label
        self.score = tk.Label(self.window, text=f"Score: {self.quiz.score} / {self.quiz.question_number}", fg="white", bg=THEME_COLOR,font=("Arial", 12, "bold"))
        self.score.grid(row=0, column=1, pady=10)

        self.cat = tk.Label(self.window, text=f"Category: {self.quiz.category} ", fg="white", bg=THEME_COLOR,font=("Arial", 10, "bold"))
        self.cat.grid(row=0, column=0, pady=10)

        #text_box
        self.frame = tk.Canvas(width=300, height=250, highlightthickness=0, background="white")
        #x=150 and y=125 are the center of frame.Canvas
        self.question = self.frame.create_text(150,125, text="hola mundo como estas hoy", font=("Arial", 18, "italic"), width=290)
        self.frame.grid(row=1, column=0, columnspan=2, pady=20, padx=20)

        #buttons
        ok_image = tk.PhotoImage(file="images/true.png")
        self.true_b = tk.Button(image=ok_image, highlightthickness=0, borderwidth=0, cursor="hand2", command=self.true_answer)
        self.true_b.grid(row=2, column=0, padx=20, pady=20)

        x_image = tk.PhotoImage(file="images/false.png")
        self.false_b = tk.Button(image=x_image, highlightthickness=0, borderwidth=0, cursor="x_cursor", command=self.false_answer)
        self.false_b.grid(row=2, column=1, padx=20, pady=20)

        self.get_next_question()

        # if user tried to close the window, it triggers to_close() function
        self.window.protocol("WM_DELETE_WINDOW", self.to_close)
        self.window.mainloop()

    def to_close(self):
        # askyesno, return True/False
        self.new_game = tk.messagebox.askyesno(message="Another game ?", icon="question")
        self.window.destroy()

    def true_answer(self):
        is_right = self.quiz.check_answer("True")
        self.give_feedback(is_right)

    def false_answer(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)


    def get_next_question(self):
        self.frame.configure(background="white")
        self.score.configure(text=f"Score: {self.quiz.score} / {self.quiz.question_number}")
        if self.quiz.still_has_questions():
            #solicita nueva pregunta y la despliega
            q_text = self.quiz.next_question()
            self.frame.itemconfig(self.question, text=q_text)

            self.cat.configure(text=f"Category: {self.quiz.category} ")
        else:
            self.frame.itemconfig(self.question, text="You have reached the end of the quiz")
            self.true_b.config(state="disabled")
            self.false_b.config(state="disabled")
            self.to_close()

    def give_feedback(self, is_right):
        if is_right:
            self.frame.configure(background="green")
        else:
            self.frame.configure(background="red")

        self.window.after(1000, self.get_next_question)



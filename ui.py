from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"

class QuizInterface:

    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(padx=20, pady=20, bg=THEME_COLOR)

        # Score label
        self.score_label = Label(text=f"Score: 0", bg=THEME_COLOR, fg="white")
        self.score_label.grid(column=1, row=0)
        # Question label
        self.question_canvas = Canvas(width=300, height=250, bg="white", highlightthickness=0)
        self.question_text = self.question_canvas.create_text(
            150,
            125,
            width=280,
            text="",
            fill=THEME_COLOR,
            font=("Arial", 20, "italic")
        )
        self.question_canvas.grid(column=0, row=1, columnspan=2, pady=50)

        # True button
        true_button_image = PhotoImage(file="images/true.png")
        self.true_button = Button(
            image=true_button_image,
            highlightthickness=0,
            borderwidth=0,
            relief="flat",
            bg=THEME_COLOR,
            activebackground=THEME_COLOR,
            command=self.true_pressed
        )
        self.true_button.grid(column=0, row=2)

        # False button
        false_button_image = PhotoImage(file="images/false.png")
        self.false_button = Button(
            image=false_button_image,
            highlightthickness=0,
            borderwidth=0,
            relief="flat",
            bg=THEME_COLOR,
            activebackground=THEME_COLOR,
            command=self.false_pressed
        )
        self.false_button.grid(column=1, row=2)

        self.get_next_question()

        self.window.mainloop()

    def get_next_question(self):
        self.question_canvas.config(bg="white")
        if self.quiz.still_has_questions():
            self.score_label.config(text=f"Score: {self.quiz.score}")
            q_text = self.quiz.next_question()
            self.question_canvas.itemconfig(self.question_text, text=q_text)
        else:
            self.question_canvas.itemconfig(self.question_text, text="You've reached the end of the quiz.")
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")

    def true_pressed(self):
        answer = "True"
        is_right = self.quiz.check_answer(answer)
        self.give_feedback(is_right)

    def false_pressed(self):
        answer = "False"
        is_right = self.quiz.check_answer(answer)
        self.give_feedback(is_right)

    def give_feedback(self, is_right):
        if is_right:
            self.question_canvas.config(bg="green")
        else:
            self.question_canvas.config(bg="red")

        self.window.after(1000, self.get_next_question)

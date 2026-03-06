import tkinter as tk
from tkinter import ttk, messagebox
import random
import time

# ----- 題庫 -----
default_words = [
    "apple",
    "banana",
    "computer",
    "python",
    "keyboard",
    "window",
    "internet",
    "program",
    "function",
    "variable",
    "development",
    "challenge",
    "education",
    "science",
    "data",
    "algorithm",
]

# ----- 難度 -----
difficulties = {"Normal": 10, "Hard": 6, "Nightmare": 3}


class TypingGame:
    def __init__(self, root):

        self.root = root
        self.root.title("Speed Typing Challenge")
        self.root.geometry("720x520")
        self.root.configure(bg="#0f253f")

        # ---------- 變數 ----------
        self.word_bank = default_words.copy()

        self.total_rounds = 5
        self.current_round = 0
        self.correct = 0
        self.wrong = 0
        self.timeout = 0

        self.time_limit = 6
        self.remaining = 0

        self.current_word = ""
        self.start_time = 0

        self.timer = None

        # ---------- UI ----------
        self.title = tk.Label(
            root,
            text="Speed Typing Challenge",
            font=("Helvetica", 24, "bold"),
            bg="#0f253f",
            fg="white",
        )
        self.title.pack(pady=20)

        # 回合數
        frame1 = tk.Frame(root, bg="#0f253f")
        frame1.pack()

        tk.Label(
            frame1, text="Rounds:", font=("Helvetica", 14), bg="#0f253f", fg="white"
        ).pack(side="left")

        self.round_var = tk.StringVar(value="5")

        tk.Entry(
            frame1, textvariable=self.round_var, width=5, font=("Helvetica", 14)
        ).pack(side="left")

        # 難度
        frame2 = tk.Frame(root, bg="#0f253f")
        frame2.pack(pady=10)

        self.diff = tk.StringVar(value="Normal")

        for d in difficulties:
            tk.Radiobutton(
                frame2, text=d, variable=self.diff, value=d, indicatoron=False, width=10
            ).pack(side="left", padx=5)

        # 自訂題庫
        frame3 = tk.Frame(root, bg="#0f253f")
        frame3.pack(pady=5)

        tk.Label(frame3, text="Custom Word:", bg="#0f253f", fg="white").pack(
            side="left"
        )

        self.custom_entry = tk.Entry(frame3, width=15)
        self.custom_entry.pack(side="left")

        tk.Button(frame3, text="Add", command=self.add_word).pack(side="left", padx=5)

        # Start
        self.start_btn = tk.Button(
            root,
            text="Start Game",
            font=("Helvetica", 14, "bold"),
            command=self.start_game,
        )
        self.start_btn.pack(pady=10)

        # 題目
        self.prompt = tk.Label(
            root, text="", font=("Helvetica", 26), bg="#0f253f", fg="white"
        )
        self.prompt.pack(pady=10)

        # 輸入
        self.input_var = tk.StringVar()

        self.entry = tk.Entry(
            root, textvariable=self.input_var, font=("Helvetica", 20), justify="center"
        )
        self.entry.pack(ipadx=80, ipady=8)

        self.entry.bind("<KeyRelease>", self.check_typing)
        self.entry.bind("<Return>", self.submit)

        # 時間
        self.time_label = tk.Label(
            root, text="Time: --", font=("Helvetica", 16), bg="#0f253f", fg="white"
        )
        self.time_label.pack(pady=5)

        # feedback
        self.feedback = tk.Label(root, text="", font=("Helvetica", 14), bg="#0f253f")
        self.feedback.pack()

        # WPM
        self.wpm_label = tk.Label(
            root, text="WPM: 0", font=("Helvetica", 16), bg="#0f253f", fg="cyan"
        )
        self.wpm_label.pack(pady=5)

    # ---------- 自訂題庫 ----------
    def add_word(self):

        word = self.custom_entry.get().strip()

        if word:
            self.word_bank.append(word)
            self.custom_entry.delete(0, "end")
            messagebox.showinfo("Added", f"{word} added to word bank")

    # ---------- 開始遊戲 ----------
    def start_game(self):

        try:
            self.total_rounds = int(self.round_var.get())
        except:
            messagebox.showerror("Error", "Rounds must be number")
            return

        self.time_limit = difficulties[self.diff.get()]

        self.correct = 0
        self.wrong = 0
        self.timeout = 0
        self.current_round = 0

        self.next_round()

    # ---------- 下一回合 ----------
    def next_round(self):

        if self.timer:
            self.root.after_cancel(self.timer)

        if self.current_round >= self.total_rounds:
            self.end_game()
            return

        self.current_round += 1

        self.current_word = random.choice(self.word_bank)

        self.prompt.config(text=self.current_word)

        self.input_var.set("")
        self.entry.focus()

        self.remaining = self.time_limit
        self.start_time = time.time()

        self.countdown()

    # ---------- 倒數 ----------
    def countdown(self):

        self.remaining -= 0.1

        self.time_label.config(text=f"Time: {self.remaining:.1f}")

        if self.remaining <= 0:
            self.timeout += 1
            self.feedback.config(text="Timeout!", fg="orange")
            self.root.after(800, self.next_round)
            return

        self.timer = self.root.after(100, self.countdown)

    # ---------- 即時顏色回饋 ----------
    def check_typing(self, event):

        typed = self.input_var.get()

        correct_part = self.current_word[: len(typed)]

        if typed == correct_part:
            self.entry.config(fg="lightgreen")
        else:
            self.entry.config(fg="red")

        # 計算WPM
        elapsed = time.time() - self.start_time

        if elapsed > 0:
            wpm = (len(typed) / 5) / (elapsed / 60)
            self.wpm_label.config(text=f"WPM: {int(wpm)}")

    # ---------- 提交 ----------
    def submit(self, event=None):

        if self.timer:
            self.root.after_cancel(self.timer)

        typed = self.input_var.get()

        if typed == self.current_word:
            self.correct += 1
            self.feedback.config(text="Correct!", fg="lightgreen")
        else:
            self.wrong += 1
            self.feedback.config(text=f"Wrong ({self.current_word})", fg="red")

        self.root.after(700, self.next_round)

    # ---------- 結算 ----------
    def end_game(self):

        accuracy = (self.correct / self.total_rounds) * 100

        result = tk.Toplevel(self.root)
        result.title("Result")
        result.geometry("320x260")

        tk.Label(result, text="Game Result", font=("Helvetica", 18, "bold")).pack(
            pady=10
        )

        tk.Label(result, text=f"Rounds : {self.total_rounds}").pack()
        tk.Label(result, text=f"Correct : {self.correct}").pack()
        tk.Label(result, text=f"Wrong : {self.wrong}").pack()
        tk.Label(result, text=f"Timeout : {self.timeout}").pack()
        tk.Label(result, text=f"Accuracy : {accuracy:.1f}%").pack(pady=10)

        tk.Button(result, text="Close", command=result.destroy).pack(pady=10)


# ---------- 主程式 ----------
def main():

    root = tk.Tk()

    game = TypingGame(root)

    root.mainloop()


if __name__ == "__main__":
    main()

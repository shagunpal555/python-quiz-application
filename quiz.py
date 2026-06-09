import random
import time

from colorama import Fore, init

init(autoreset=True)


class Quiz:

    def __init__(self, questions, player_name):

        self.questions = questions
        self.player_name = player_name

        self.score = 0
        self.correct_answers = 0
        self.wrong_answers = 0

        self.wrong_questions = []

    def load_high_score(self):

        try:

            with open("highscore.txt", "r") as file:
                return int(file.read())

        except FileNotFoundError:

            return 0

    def save_high_score(self):

        with open("highscore.txt", "w") as file:

            file.write(str(self.score))

    def save_leaderboard(self):

        with open("leaderboard.txt", "a") as file:

            file.write(
                f"{self.player_name} : {self.score}\n"
            )

    def show_leaderboard(self):

        try:

            best_scores = {}

            with open("leaderboard.txt", "r") as file:

                for line in file:

                    name, score = line.strip().split(" : ")

                    score = int(score)

                    if name not in best_scores:

                        best_scores[name] = score

                    elif score > best_scores[name]:

                        best_scores[name] = score

            scores = list(best_scores.items())

            scores.sort(
                key=lambda x: x[1],
                reverse=True
            )

            print("\n🏆 LEADERBOARD\n")

            for rank, (name, score) in enumerate(
                scores[:5],
                start=1
            ):

                print(
                    f"{rank}. {name} : {score}"
                )

        except FileNotFoundError:

            print("No leaderboard found.")

    def show_wrong_answers(self):

        if not self.wrong_questions:

            print("\n🎉 Perfect Score!")
            print("No wrong answers.")

            return

        print("\n" + "=" * 40)
        print("❌ WRONG ANSWER REVIEW")
        print("=" * 40)

        for item in self.wrong_questions:

            print(
                f"\nQuestion: {item['question']}"
            )

            print(
                f"Your Answer    : {item['your_answer']}"
            )

            print(
                f"Correct Answer : {item['correct_answer']}"
            )

            print("-" * 40)

    def run(self):

        self.score = 0
        self.correct_answers = 0
        self.wrong_answers = 0

        self.wrong_questions = []

        random.shuffle(self.questions)

        high_score = self.load_high_score()

        print(
            Fore.YELLOW +
            f"\n🏆 Current High Score: {high_score}"
        )

        for q in self.questions:

            print("\n" + q["question"])

            for option in q["options"]:

                print(option)

            start_time = time.time()

            user_answer = input(
                "\nEnter your answer: "
            ).upper()

            end_time = time.time()

            time_taken = end_time - start_time

            if time_taken > 15:

                print(
                    Fore.MAGENTA +
                    "⏰ Time's up!"
                )

                print(
                    f"You took {round(time_taken, 2)} seconds"
                )

                self.wrong_answers += 1

                self.wrong_questions.append({

                    "question": q["question"],
                    "your_answer": "TIME OUT",
                    "correct_answer": q["answer"]

                })

                continue

            if user_answer == q["answer"]:

                print(
                    Fore.GREEN +
                    "✅ Correct!"
                )

                self.score += 1
                self.correct_answers += 1

            else:

                print(
                    Fore.RED +
                    "❌ Wrong!"
                )

                self.wrong_answers += 1

                self.wrong_questions.append({

                    "question": q["question"],
                    "your_answer": user_answer,
                    "correct_answer": q["answer"]

                })

                print(
                    f"Correct Answer: {q['answer']}"
                )

        total_questions = len(self.questions)

        accuracy = (
            self.correct_answers /
            total_questions
        ) * 100

        print(
            Fore.CYAN +
            f"\n🎯 Final Score: {self.score}/{total_questions}"
        )

        print("\n" + "=" * 30)
        print("📊 QUIZ SUMMARY")
        print("=" * 30)

        print(
            f"👤 Player           : {self.player_name}"
        )

        print(
            f"✅ Correct Answers : {self.correct_answers}"
        )

        print(
            f"❌ Wrong Answers   : {self.wrong_answers}"
        )

        print(
            f"🎯 Accuracy        : {accuracy:.2f}%"
        )

        print(
            f"🏁 Final Score     : {self.score}/{total_questions}"
        )

        if self.score > high_score:

            print(
                Fore.GREEN +
                "🎉 New High Score!"
            )

            self.save_high_score()

        self.save_leaderboard()

        self.show_leaderboard()

        self.show_wrong_answers()
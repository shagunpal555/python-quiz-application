from questions import questions_data
from quiz import Quiz


print("\n📚 Choose Category:")

print("1. Python")
print("2. GK")
print("3. Computer Basics")
print("4. Logical Reasoning")
print("5. Math")

choice = input("\nEnter choice: ")

if choice == "1":
    selected_questions = questions_data["python"]

elif choice == "2":
    selected_questions = questions_data["gk"]

elif choice == "3":
    selected_questions = questions_data["computer"]

elif choice == "4":
    selected_questions = questions_data["reasoning"]

elif choice == "5":
    selected_questions = questions_data["math"]

else:
    print("❌ Invalid choice!")
    exit()

player_name = input("\nEnter your name: ")

quiz = Quiz(selected_questions, player_name)

while True:

    quiz.run()

    play_again = input("\nPlay again? (yes/no): ").lower()

    if play_again != "yes":
        print("👋 Thanks for playing!")
        break
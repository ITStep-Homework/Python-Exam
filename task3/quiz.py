def play_quiz():
    print("Добро пожаловать в Викторину!")
    print()
    questions = {
        "Столица Франции?": "париж",
        "2 + 2?": "4",
        "Цвет неба?": ("синий", "голубой")
    }
    score = 0

    for question, answer in questions.items():
        user_answer = input(question + " ").lower()
        if user_answer in answer:
            print("Правильно!")
            print()
            score += 1
        else:
            print(f"Неправильно. Правильный ответ: {answer}")
            print()

    print(f"Вы набрали {score} из {len(questions)} баллов.")

if __name__ == "__main__":
    play_quiz()
import random

def choose_word():
    words = ["python", "java", "kotlin", "javascript"]
    return random.choice(words)

def display_word(word, guessed_letters):
    return " ".join([letter if letter in guessed_letters else "_" for letter in word])

def play_hangman():
    print("Добро пожаловать в игру Виселица!")
    word = choose_word()
    guessed_letters = set()
    attempts = 6

    while attempts > 0:
        print(display_word(word, guessed_letters))
        guess = input("Введите букву: ").lower()
        if guess in guessed_letters:
            print("Вы уже угадали эту букву.")
        elif guess in word:
            guessed_letters.add(guess)
            if all(letter in guessed_letters for letter in word):
                print(f"Поздравляем, вы угадали слово: {word}")
                break
        else:
            attempts -= 1
            print(f"Неверно. Осталось попыток: {attempts}")
        if attempts == 0:
            print(f"Вы проиграли. Загаданное слово было: {word}")

if __name__ == "__main__":
    play_hangman()
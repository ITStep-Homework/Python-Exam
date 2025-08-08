import random

def play_guess_the_number():
    print("Добро пожаловать в игру Угадывание числа!")
    number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Введите ваше предположение (1-100): "))
            attempts += 1
            if guess < number:
                print("Слишком мало!")
            elif guess > number:
                print("Слишком много!")
            else:
                print(f"Поздравляем! Вы угадали число {number} за {attempts} попыток.")
                break
        except ValueError:
            print("Неверный ввод, попробуйте снова.")

if __name__ == "__main__":
    play_guess_the_number()
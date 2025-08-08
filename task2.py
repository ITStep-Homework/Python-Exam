import random

choices = {
    1: "камень",
    2: "ножницы",
    3: "бумага"
}

def get_computer_choice():
    return random.choice(["камень", "ножницы", "бумага"])

def determine_winner(player, computer):
    if choices[player] == computer:
        return "Ничья!"
    elif (choices[player] == "камень" and computer == "ножницы") or \
         (choices[player] == "ножницы" and computer == "бумага") or \
         (choices[player] == "бумага" and computer == "камень"):
        return "Вы выиграли!"
    else:
        return "Вы проиграли!"

def play_game():
    print("Добро пожаловать в игру Камень, Ножницы, Бумага!")
    win_games = 0
    total_games = 0
    while True:
        try:
            print()
            player_choice = int(input("Введите ваш выбор:\n1. Камень\n2. Ножницы\n3. Бумага\n"))
            computer_choice = get_computer_choice()
            print(f"Компьютер выбрал: {computer_choice}")
            result = determine_winner(player_choice, computer_choice)
            print(result)
            if result == "Вы выиграли!":
                win_games += 1
            total_games += 1
            play_again = int(input("Хотите сыграть снова? (1-да/2-нет): "))
            if play_again == 2:
                print()
                print(f"Вы выиграли {win_games} из {total_games} игр.")
                break
            else:
                continue
        except ValueError:
            print("Неверный выбор, попробуйте снова.")

if __name__ == "__main__":
    play_game()
def play_madlibs():
    print("Добро пожаловать в генератор MadLibs!")
    noun = input("Введите существительное: ")
    verb = input("Введите глагол: ")
    adjective = input("Введите прилагательное: ")
    adverb = input("Введите наречие: ")

    story = f"Однажды {noun} решил {verb} через лес. Это было очень {adjective} и он {adverb} смеялся."
    print("Вот ваша история:")
    print(story)

if __name__ == "__main__":
    play_madlibs()
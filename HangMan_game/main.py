import random
from categories import fruits, animals

hangman = {
    0: ("    ", "    ", "    "),
    1: ("  o  ", "    ", "    "),
    2: ("  o  ", "  |  ", "    "),
    3: ("  o  ", " /|  ", "    "),
    4: ("  o  ", " /|\\  ", "    "),
    5: ("  o  ", " /|\\  ", " /  "),
    6: ("  o  ", " /|\\  ", " / \\ "),
}


def display_man(wrong_guesses):
    print("******")
    for line in hangman[wrong_guesses]:
        print(line)
    print("******")


def display_hint(hint):
    print(" ".join(hint))


def display_answer(answer):
    print(" ".join(answer))


def main():
    category=input("choose a category to continue (friuts/animals) ").lower()
    answer=""
    if category=="friuts":
        answer=random.choice(fruits)
    elif category=="animals":
        answer=random.choice(animals)

    hint = ["_"] * len(answer)
    wrong_guessed = 0
    guessed_letters = set()
    is_running = True

    while is_running:
        display_hint(hint)
        guess = input("Enter a letter :").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Invlid input!")
            continue
        if guess in guessed_letters:
            print(f"{guess} is already guessed!")
            continue
        guessed_letters.add(guess)
        if guess in answer:
            for i in range(len(answer)):
                if guess == answer[i]:
                    hint[i] = guess
        else:
            wrong_guessed += 1
            display_man(wrong_guessed)
            print("one step closer to reach the hangman")
            print("Be carefull!")

        if "_" not in hint:
            display_answer(answer)
            print("YOU WIN !")
            is_running = False
        elif wrong_guessed >= len(hangman) - 1:
            display_answer(answer)
            print("YOU LOSE")
            is_running = False


if __name__ == "__main__":
    main()

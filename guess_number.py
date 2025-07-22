import random

number=random.randint(1,20)
chances=5

while(chances>0):
    guessed_number=int(input("try a new number: "))
    if number==guessed_number:
        print("Well done!")
        break
    elif guessed_number>number :
        print("try a smaller number")
        chances-=1
    elif guessed_number<number:
        print("try a larger number")
        chances-=1
    if chances==0:
        break
if chances==0:
    print("you lose...")
    print(number)

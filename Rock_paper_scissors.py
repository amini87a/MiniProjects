import random
print("Welocome to our funny and old game : Rock,paper,scissors!")
player_name=input("please enter your name to start the game :")
number_of_rounds=int(input("please enter amount of the rounds :"))
def playing(pn,number_of_rounds):
    rounds=1
    machine_score=0
    player_score=0
    while(rounds<=number_of_rounds):
        machine_choice=random.choice(["Rock","Paper","Scissors"])
        player_choice=input("choose your action (Rock,Paper,Scissors) :")
        player_choice=player_choice.capitalize()
        machine_choice=machine_choice.capitalize()
        if player_choice not in ["Rock","Paper","Scissors"]:
            print("choose a right action!")
            continue
        if (machine_choice=="Paper" and player_choice=="Scissors")or (machine_choice=="Rock" and player_choice=="Paper")or (machine_choice=="Scissors" and player_choice=="Rock"):
            player_score+=1
            print(f"lucky {pn} now you have {player_score} scores!")
        elif (player_choice=="Paper" and machine_choice=="Scissors")or (player_choice=="Rock" and machine_choice=="Paper")or (player_choice=="Scissors" and machine_choice=="Rock"):
            machine_score+=1
            print(f"lucky machine now you have {machine_score} scores!")
        elif player_choice==machine_choice:
            print("same actions!")
            continue
        
        print(f"player choice:{player_choice}/n machine choice:{machine_choice}")
        rounds+=1
    
    if machine_score>player_score:
        return f"winner of this game is machine with score :{machine_score}"
    elif machine_score<player_score:
        return f"you are the lucky winner with score :{player_score}"
    return "same scores! /n perfect!!"

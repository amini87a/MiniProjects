import random
import operator
from datetime import datetime
import time
def main():
    score=0
    rand=1    
    operators={'+': operator.add,'-':operator.sub,'/':operator.truediv,'*':operator.mul}
    while rand<=5:
        first_operand=random.randint(1,9)
        second_operand=random.randint(1,9)
        symbol=random.choice(list(operators.keys()))
        expression=operators[symbol]
        if symbol=='/':
            while second_operand==0 or first_operand%second_operand!=0:
                first_operand=random.randint(1,9)
                second_operand=random.randint(1,9)
        if symbol =='-':
            while first_operand<second_operand :
              first_operand=random.randint(1,9)
              second_operand=random.randint(1,9)
        before=time.time()
        user_answer=int(input(f"{first_operand}{symbol}{second_operand}="))
        after=time.time()
        delta=after-before
        answer=expression(first_operand,second_operand)
        if delta<=4:
            if answer==user_answer:
                score+=1
                print(f"you have already {score} score ! keep going...")
            else:
                print(f" wrong choice ! the answer was {answer}")
        else:
            print("time out")
        rand+=1
    if score>=3:
        print("you won!")
    else:
        print("you lose!")
if __name__=="__main__":
    main()
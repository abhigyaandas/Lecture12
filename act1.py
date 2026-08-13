total_chores=6
original=total_chores
print(f"Your total mumber of chores is {original}")

completed=0
chore_num=1

while chore_num<=total_chores:
    if chore_num==1:
        next_chore=("Do your bed")
    elif chore_num==2:
        next_chore=("Pack up bag")
    elif chore_num==3:
        next_chore=("Start to make food")
    elif chore_num==4:
        next_chore=("Finish HW")
    elif chore_num==5:
        next_chore=("Fill up water")
    else:
        next_chore=("Wash dishes")

    answer=input(f"Did you finish your chores {next_chore} (Yes/No):  ")

    if answer=="yes":
        completed+=1
        chore_num+=1
        print("Good Job! Do your next task")
    elif answer=="no":
        print("Finish work")
    else:
        print("DID NOT UNDERSTAND TRY AGAIN")

    print("Chores remaining: ", total_chores-completed)
    print()
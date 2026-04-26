import random
a=["rock","paper" ,"scissor"]
user = input("Enter choice : ")
computer = random.choice(a)

if (user == "rock" and computer == "paper") or (user == "scissor" and computer == "rock") or (user == "paper" and computer == "scissor"):
    print("computer choose :", computer)
    print("you choose :", user)
    print("computer wins")
elif (user == computer):
    print("computer choose :", computer)
    print("you choose :", user)
    print("its a Tie!")
else:
    print("computer choose :", computer)
    print("you choose :", user)
    print("you  win!")  
          


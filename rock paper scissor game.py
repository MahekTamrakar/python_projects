import random
l = ["rock","paper","scissor"]
user = input("enter your move:")


system = random.choice(l)
print("system move:",system)
if user == system:
    print("its a tie.......")
elif (user == "rock" and system == "scissor") or (user == "paper" and system == "rock") or (user == "scissor" and system == "paper"):
    print("user wins!!!!!!")
elif (user == "scissor" and system == "rock") or (user == "rock" and system == "paper") or (user == "paper" and system == "scissor"):
    print("system wins!!!!")
else:
    print("invalid move....")




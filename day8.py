import random

# # print(random.random())
# random_num = random.randint(1, 30)
# print(random_num)

# count = 0
# max_limit = 3
# while True:
#     print(f"life remainining {max_limit-count}")
#     count = count + 1
#     user_num = int(input("Enter the number: "))
#     if user_num == random_num:
#         print(f"Number guessed successfully in {count} times")
#         break

#     else:
#         if count >= max_limit:
#             print(f"Limit reached  random number is {random_num}")
#             break

#         if user_num < random_num:
#             print("")
#         elif user_num > random_num:
#             print("")
#         print("try again ")


"""
(
    com == r
    and
    user == p
)
or
(
    com == p
    and
    user == s
)
or

(
    com == s
    and
    user == r
)

"""

# data = ["r", "p", "s"]
# computer = random.choice(data)
# print(computer)

# while True:
#     user = input("Enter the value ")
#     if user == computer:
#         print("Tie")
#     elif (
#         (computer == "p" and user == "s")
#         or (computer == "s" and user == "r")
#         or (computer == "r" and user == "p")
#     ):
#         print("User Win")
#     else:
#         print("Computer Win")
#     break


# user = input("Enter Rock (r), Paper (p), or Scissors (s): ").lower()


import random

data = ["rock", "paper", "scissors"]
mapping = {"r": "rock", "p": "paper", "s": "scissors"}
while True:
    computer = random.choice(data)
    user_input = input("Enter Rock (r), Paper (p), or Scissors (s): ").lower()
    user = mapping.get(user_input)

    if user not in data:
        print("Invalid input. Please enter rock, paper, or scissors.")
        continue

    print("You chose:", user)
    print("Computer chose:", computer)

    if user == computer:
        print("tie")
    elif (
        (computer == "paper" and user == "scissors")
        or (computer == "scissors" and user == "rock")
        or (computer == "rock" and user == "paper")
    ):
        print("you win")
    else:
        print("you lose")

    game = input("Do you want to play again y/n ").lower()
    if game == "n":
        break
# Rock paper scissors
import random
Rock = '''
    ______
___'    ____)
        (____)
        (_____)
        (____)
---.__(___)
'''

paper = '''
    _______
___'   ____)____
        ______)
        _______)
       _______)
---._________)
'''
scissors = '''
    _______
___'   ____)____
        ______)
       _________)
       (____)
---.__(___)
'''


# print(Rock)
# print(paper)
# print(scissors)

game_images = [Rock, paper, scissors]

user_choice= int(input("What do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors: "))
if user_choice >= 0 and user_choice <= 2:
    print(game_images[user_choice])
computer_choice = random.randint(0, 2)
print("computer chose:")
print(game_images[computer_choice])

if user_choice >= 3 or user_choice <= 0:
    print("You typed an invalid number. You lose!")
elif user_choice == 0 and computer_choice == 2:
    print("You win!")
elif computer_choice == 0 and user_choice == 2:
    print("You lose!")
elif computer_choice > user_choice:
    print("You lose!")
elif user_choice > computer_choice:
    print("You win!")
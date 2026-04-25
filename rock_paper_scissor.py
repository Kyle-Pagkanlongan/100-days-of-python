import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
   _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissor = '''
   _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

# 1. Store images in a list so we can access them by index
game_images = [rock, paper, scissor]

# 2. Get user input and convert to an integer for easier math
user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissor \n"))

# 3. Check for invalid numbers before running the game logic
if user_choice >= 3 or user_choice < 0: 
    print("You typed an invalid number, you lose!") 
else:
    # Print user's choice
    print(game_images[user_choice])

    # 4. Computer makes a random choice
    computer_choice = random.randint(0, 2)
    print("Computer chose:")
    print(game_images[computer_choice])


    if user_choice == 0 and computer_choice == 2:
        print("You win!")
    elif computer_choice == 0 and user_choice == 2:
        print("You lose")
    elif computer_choice > user_choice:
        print("You lose")
    elif user_choice > computer_choice:
        print("You win!")
    elif computer_choice == user_choice:
        print("It's a draw")
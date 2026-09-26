import random

choices = ["stone", "paper", "scissors"]

while True:
    user_choice = input("Enter stone, paper, or scissors (or 'quit' to stop): ").lower()
    
    if user_choice == 'quit':
        print("Thanks for playing!")
        break
        
    if user_choice not in choices:
        print("Invalid choice. Please try again.")
        continue
        
    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")
    
    if user_choice == computer_choice:
        print("It's a tie!\n")
    elif (user_choice == 'stone' and computer_choice == 'scissors') or \
         (user_choice == 'paper' and computer_choice == 'stone') or \
         (user_choice == 'scissors' and computer_choice == 'paper'):
        print("You win!\n")
    else:
        print("You lose!\n")
import random

choices = ["Water", "Gun", "Snake"]
wins = {"Snake": "Water", "Water": "Gun", "Gun": "Snake"}

user_score = 0
computer_score = 0

while True:
    user_choice = input("Enter your choice (Snake, Water, Gun) or 'Quit': ").capitalize()
    
    if user_choice == "Quit":
        print(f"Final Score -> You: {user_score} | Computer: {computer_score}")
        break
        
    if user_choice not in choices:
        print("Invalid Input! Please choose Snake, Water, or Gun.")
        continue

    computer_choice = random.choice(choices)
    print(f"You chose {user_choice} and computer chose {computer_choice}")
    
    if computer_choice == user_choice:
        print("It's a draw")
    elif wins[user_choice] == computer_choice:
        print("You won!")
        user_score += 1
    else:
        print("You lose!")
        computer_score += 1
        
    play_again = input("Wanna play again? (Yes/No): ")
    if play_again in ["No", "no"]: 
        print(f"Thanks for playing! Final Score -> You: {user_score} | Computer: {computer_score}")
        break
    elif play_again in ["Yes", "yes"]:
        continue
    
    valid_responses = ["No", "Yes", "no", "yes"]
    if play_again not in valid_responses:
        print("Invalid Input. Exiting game.")
        break
      

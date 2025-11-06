from random import *

# Game state variables
current_sign = ""
current_num1 = 0
display_num1 = ""
current_num2 = 0
display_num2 = ""
current_score = 0
current_life = ""
question_count = 1
current_diff = ""
answer = 0

def display_welcome():
    #Displays welcome message and initial menu
    print("\n" + "="*50)
    print("Welcome to the Math Quiz Simulator")
    print("="*50)

def display_menu():
    #Displays the main menu with difficulty options
    print("\nSelect Difficulty")
    print("-" * 20)
    print("1. Easy")
    print("2. Medium") 
    print("3. Advanced")
    print("Q. Quit")

def display_game_screen():
    #Displays the current game state
    print("\n" + "="*50)
    print(f"Difficulty: {current_diff.capitalize()}")
    print(f"Score: {current_score} | Question: {question_count}/10 | Life: {get_life_display()}")
    print("-" * 50)
    print(f"Question: {display_num1} {current_sign} {display_num2} = ?")

def get_life_display():
    #Returns life display as text
    if current_life == "full": return "████ 100%"
    elif current_life == "damaged": return "██░░ 50%"
    else: return "░░░░ 0%"

def validate_input(prompt, valid_choices):
    #Validates user input against given choices
    while True:
        user_input = input(prompt).strip().lower()
        if user_input in valid_choices:
            return user_input
        print("Invalid input. Please try again.")

def generate_question():
    #Generates a new math question
    global current_num1, current_num2, current_sign, display_num1, display_num2
    current_num1 = rng(current_diff)
    current_num2 = rng(current_diff) 
    current_sign = choice(["+", "-"])
    display_num1 = f"({current_num1})" if current_num1 < 0 else str(current_num1)
    display_num2 = f"({current_num2})" if current_num2 < 0 else str(current_num2)

def rng(difficulty):
    #Random number generator based on difficulty
    if difficulty == "easy": return randint(-9,9)
    elif difficulty == "medium": return randint(-99, 99)
    else: return randint(-9999,9999)

def life_update(status):
    #Updates life status
    global current_life
    current_life = status
    if status == "dead":
        end_game("lose")

def is_correct():
    #Checks if user's answer is correct
    global answer, question_count, current_score
    
    if current_sign == "+": 
        answer = current_num1 + current_num2
    else: 
        answer = current_num1 - current_num2
    
    try: 
        user_answer = int(input("Your answer: ").strip())
    except: 
        user_answer = None
        print("Please enter a valid number!")
    
    if user_answer == answer:
        print("Correct!")
        current_score += 10 if current_life == "full" else 5
        
        if question_count == 10: 
            end_game("win")
        else: 
            question_count += 1
            generate_question()
            life_update("full") 
            return True
    else:
        print(f"Wrong! Try Again!")
        if current_life == "full":
            life_update("damaged")
        else: 
            life_update("dead")
        return False

def end_game(state):
    #Displays end game results
    print("\n" + "="*50)
    if state == "win":
        print("Great Job!!!")
        print("You completed all 10 questions!")
    else:
        print("You'll get them next time")
        print("Game Over!")
    
    print("=" * 50)
    print(f"Final Score: {current_score}")
    print(f"Difficulty: {current_diff.capitalize()}")
    print(f"Questions Completed: {question_count}/10")
    print("="*50)
    
    # Ask if user wants to play again
    play_again = validate_input("\nWould you like to play again? (yes/no): ", ["yes", "no", "y", "n"])
    if play_again in ["yes", "y"]:
        reset_game()
        main()
    else:
        print("Thank you for playing!")
        quit()

def reset_game():
    #Resets game variables to initial state
    global current_score, question_count, current_life
    current_score = 0
    question_count = 1
    current_life = "full"

def main():
    #Main game loop
    display_welcome()
    
    while True:
        display_menu()
        choice = validate_input("\nChoose an option (1-3 or Q): ", ["1", "2", "3", "q"])
        
        if choice == "q":
            print("Thank you for playing!")
            quit()
        
        # Set difficulty based on choice
        difficulties = {"1": "easy", "2": "medium", "3": "advanced"}
        global current_diff, current_life
        current_diff = difficulties[choice]
        current_life = "full"
        
        print(f"\nStarting {current_diff.capitalize()} difficulty game!")
        print("You have 2 lives. Get ready!")
        
        # Generate and display first question
        generate_question()
        
        # Game loop
        while question_count <= 10 and current_life != "dead":
            display_game_screen()
            is_correct()
            
            # Pause between questions if game continues
            if question_count <= 10 and current_life != "dead":
                input("\nPress Enter to continue to next question...")

# Start the game
main()
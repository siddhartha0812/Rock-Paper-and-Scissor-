import random
import speech_recognition as sr
import os

print("-.-.- WELCOME TO THE GAME -.-.-")

def clr_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_user_choice(input_method, vaild_option, choice_map):
    return listen_choice(vaild_option, choice_map) if input_method == 'speak' else type_choice(vaild_option)

def listen_choice(vaild_option, choice_map):
    recognizer = sr.Recognizer()
    max_attempt = 3
    attempt = 0

    while attempt < max_attempt:
        with sr.Microphone() as source:
            print("Please say (Stone, Paper, Scissors):")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            try:
                audio = recognizer.listen(source, phrase_time_limit = 3)
                choice = recognizer.recognize_google(audio, language='en-US').lower()

                mapped_choice = choice_map.get(choice, choice)
                if mapped_choice in vaild_option:
                    return mapped_choice
                else:
                    print("Invalid choice. Please Say - 'STONE , PAPER , SCISSOR'")
            except sr.UnknownValueError:
                print("Sorry, I didn't catch that. Please try again.")
            except sr.RequestError as e:
                print("Sorry , I'm having trouble accessing the speech recognition service. Please try again.")
                break        
        attempt += 1
        print(f"Sorry , you have {max_attempt - attempt} attempts left.")
        return None
    
def type_choice(vaild_option):
    while True:
        choice = input("Enter the choose (Stone , Paper , Scissors): ").strip().lower()
        if choice in vaild_option:
            return choice
        print("Invaild choice. Please choose a valid option.")

def select_input_method():
    while True:
        method = input("Please choose an input method by typing 'speak' or 'type': ").strip().lower()
        if method in ['speak', 'type']:
            return method
        print("Invalid method. Please choose a valid method.")

def replay_game(input_method):
    while True:
        if input_method == 'speak':
            recognizer = sr.Recognizer()
            with sr.Microphone() as source:
                print("Do you want to play again? Please say 'yes' or 'no'.")
                recognizer.adjust_for_ambient_noise(source, duration = 0.2)
                try:
                    audio = recognizer.listen(source, phrase_time_limit = 1)
                    choice = recognizer.recognize_google(audio, language='en-US').lower()
                    if choice in ['yes', 'yes i want', 'han','ha']:
                        return True
                    elif choice in ['no', "no i don't", "no i don't want", 'no']:
                        return False
                    print("Invaild input. Please say 'yes' or 'no'.")
                except sr.UnknownValueError:
                    print("Sorry, I didn't catch that. Please try again.")
                except sr.RequestError as e:
                    print("Sorry , I'm having trouble accessing the speech recognition service {e}. Please try again.")
        else:
            choice = input("Do you want to play again? Please type 'yes' or 'no'. ").strip().lower()
            if choice in ['yes']:
                return True
            elif choice in ['no']:
                return False
            print("Invaild input. Please type 'yes' or 'no'.")
                            
def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "tie"
    elif (user_choice == "stone" and computer_choice == "scissor") or \
         (user_choice == "paper" and computer_choice == "stone") or \
         (user_choice == "scissor" and computer_choice == "paper") :
        return "user"
    else:
        return "computer"
    
def play_game():
    vaild_option = ["stone", "paper", "scissors"]
    choice_map = {
        "rock": "stone", "stone": "stone", "papers": "paper",
        "scissor": "scissors", "scissors": "scissors"
    }

    user_score, computer_score = 0, 0
    input_method = select_input_method()

    print(f"You have choose -- {input_method} -- method to play the game.")
    
    while True:
        computer_choice = random.choice(vaild_option)
        user_choice = get_user_choice(input_method, vaild_option, choice_map)

        if not user_choice:
            print("Invaild input. Please try again.")
            continue

        print(f"You choose {user_choice} --- Computer choose {computer_choice}")

        result = determine_winner(user_choice, computer_choice)
        if result == "tie":
            print("It's a tie!")
        elif result == "user":
            print("You win!")
            user_score += 1
        else:
            print("Computer wins!")
            computer_score += 1

        print(f"Your Score     = {user_score}\nComputer Score = {computer_score}")

        if not replay_game(input_method):
            clr_screen()
            print("<---- THANK YOU FOR PLAYING ROCK PAPER SCISSOR GAME ---->\n")
            print(f"{"FINAL SCORE":>20}\nYOU = {user_score}\nCOMPUTER = {computer_score}")
            print("You played well. Goodbye!\n")
            break

play_game()
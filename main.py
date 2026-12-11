
import levels
import questions_and_answers

running = True
name = input("Welcome to Maths Master! What's your name? ")

while running ==True: #the user is able to play multiple rounds without restarting the program

    print(f"Hi there {name}, what mode would you like to try? Each contains 5 questions. Easy (1), medium (2) or hard (3)?")
    mode = int(input(""))

    match mode: 
        case 1:
            points = levels.easy_mode(0) #Resets the points each time a subroutine is run
        case 2:
            points = levels.med_mode(0)
        case 3:
            points = levels.hard_mode(0)
        case _:
            print("That is not an option. Please restart the game.")
            quit()

    print(f"Well done {name}, you earned {points} points!")
    keep_running = input("Do you want to go again (y/n)?")
    
    if keep_running =="n":
        running = False
        print("See you next time!")

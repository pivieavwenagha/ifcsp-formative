#Creating question and answer banks for each mode to use indexing to cycle through and compare.
easy_q = ["2+3= ", "5+5= ", "23+21= ", "100-57= ", "88-12= "]
easy_a = [5,10,44,43,76]
med_q = ["45/5= ", "10*3= ", "15*4= ", "12*7= ", "27/9= "]
med_a = [9,30,60,84,3]
hard_q = ["(2+3)*4= ", "20/4*2= ", "5+2^3","3*(1+2^2)= ", "50-5*(6-2)= "]
hard_a = [20,10,13,15,30]

#Separating modes into subroutines keeps the code clean

def easy_mode(points):
    print("Entering easy mode...")
    print("Please enter all answers as symbols (e.g. 1 instead of 'one').")
    for i in range(5):
        print(easy_q[i])
        try:
            answer = int(input(""))
        except ValueError:
            print("This will be marked as incorrect. Please type a number next time.")
        else:
            if answer == easy_a[i]:
                print("Correct!")
                points+=1
            else:
                print(f"Wrong. The answer is {easy_a[i]}.")

    return points
def med_mode(points):
    print("Entering medium mode...")
    print("Please enter all answers as symbols (e.g. 1 instead of 'one').")
    for i in range(5):
        print(med_q[i])
        try:
            answer = int(input(""))
        except ValueError:
            print("This will be marked as incorrect. Please type a number next time.")
        else:
            if answer == med_a[i]:
                print("Correct!")
                points+=1
            else:
                print(f"Wrong. The answer is {med_a[i]}.")
    return points
def hard_mode(points):
    print("Entering hard mode...")
    print("Please enter all answers as symbols (e.g. 1 instead of 'one').")
    for i in range(5):
        print(hard_q[i])
        try:
            answer = int(input(""))
        except ValueError:
            print("This will be marked as incorrect. Please type a number next time.")
        else:
            if answer == hard_a[i]:
                print("Correct!")
                points+=1
            else:
                print(f"Wrong. The answer is {hard_a[i]}.")
    return points #will be used in the game summary

#Main program logic

running = True
name = input("Welcome to Maths Master! What's your name? ")

while running ==True: #the user is able to play multiple rounds without restarting the program

    print(f"Hi there {name}, what mode would you like to try? Each contains 5 questions. Easy (1), medium (2) or hard (3)?")
    mode = int(input(""))

    match mode: 
        case 1:
            points = easy_mode(0) #Resets the points each time a subroutine is run
        case 2:
            points = med_mode(0)
        case 3:
            points = hard_mode(0)
        case _:
            print("That is not an option. Please restart the game.")
            quit()

    print(f"Well done {name}, you earned {points} points!")
    keep_running = input("Do you want to go again (y/n)?")
    
    if keep_running =="n":
        running = False
        print("See you next time!")

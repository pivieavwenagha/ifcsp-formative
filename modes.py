import questions_and_answers

def easy_mode(points):
    print("Entering easy mode...")
    print("Please enter all answers as symbols (e.g. 1 instead of 'one').")
    for i in range(5):
        print(questions_and_answers.easy_q[i])
        try:
            answer = int(input(""))
        except ValueError:
            print("This will be marked as incorrect. Please type a number next time.")
        else:
            if answer == questions_and_answers.easy_a[i]:
                print("Correct!")
                points+=1
            else:
                print(f"Wrong. The answer is {questions_and_answers.easy_a[i]}.")

    return points
def med_mode(points):
    print("Entering medium mode...")
    print("Please enter all answers as symbols (e.g. 1 instead of 'one').")
    for i in range(5):
        print(questions_and_answers.med_q[i])
        try:
            answer = int(input(""))
        except ValueError:
            print("This will be marked as incorrect. Please type a number next time.")
        else:
            if answer == questions_and_answers.med_a[i]:
                print("Correct!")
                points+=1
            else:
                print(f"Wrong. The answer is {questions_and_answers.med_a[i]}.")
    return points
def hard_mode(points):
    print("Entering hard mode...")
    print("Please enter all answers as symbols (e.g. 1 instead of 'one').")
    for i in range(5):
        print(questions_and_answers.hard_q[i])
        try:
            answer = int(input(""))
        except ValueError:
            print("This will be marked as incorrect. Please type a number next time.")
        else:
            if answer == questions_and_answers.hard_a[i]:
                print("Correct!")
                points+=1
            else:
                print(f"Wrong. The answer is {questions_and_answers.hard_a[i]}.")
    return points #will be used in the game summary

# Technical Documentation
I used python 3.15.3 to complete this assignment

## Program Logic

1. Ask user for their name
2. Include user's name in a welcome message
3. Ask user to choose a difficulty mode
4. Run corresponding difficulty mode's subroutine
5. Within subroutine:
    - Ask user a question and wait for answer
    - Check if answer is correct
    - If answer is correct, award 1 point. Otherwise write a message stating correct answer.
    - Continue until all 5 questions have been asked.
6. Write summary message telling user number of points they earned.
7. Ask user if they want to try another round.
    - If yes, loop program back to mode selection
    - If no, end program

## Program Structure

```python
easy_q = ["2+3= ", "5+5= ", "23+21= ", "100-57= ", "88-12= "]
easy_a = [5,10,44,43,76]
med_q = ["45/5= ", "10*3= ", "15*4= ", "12*7= ", "27/9= "]
med_a = [9,30,60,84,3]
hard_q = ["(2+3)*4= ", "20/4*2= ", "5+2^3","3*(1+2^2)= ", "50-5*(6-2)= "]
hard_a = [20,10,13,15,30]
```
The lists include questions for each difficulty mode (easy_q, med_q, hard_q), and corresponding answers (easy_a, med_a, hard_a). These lists are stored in `questions_and_answers.py`


```python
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
```

These subroutines are stored in `modes.py`.

- Each difficulty mode has a subroutine. Program loops through and prints each element of corresponding question list to ask user a question.
- Compares user's input to index of corresponding answer list, to check if it matches.
- If it matches, program displays 'Correct!' and 1 is added to points variable.
- If user's answer does not match true answer, program tells user they were wrong and displays correct answer.
- After all 5 questions have been asked, total number of accumulated points is returned.


```python
running = True
name = input("Welcome to Maths Master! What's your name? ")

while running ==True: #while loop that keeps program running until user wants to stop

...

keep_running = input("Do you want to go again (y/n)?") 

if keep_running =="n":
    running = False
    print("See you next time!")
```
- While loop is used to keep program running indefinitely.
- At end of round, user is asked if they want to keep playing or stop.
- If 'y', program loops back to mode selection.
- If 'n', a goodbye message is displayed and program quits.

```python
match mode:
        case 1:
            points = easy_mode(0) #Starting with 0 points each time mode resets
        case 2:
            points = med_mode(0)
        case 3:
            points = hard_mode(0)
        case _: #validation
            print("That is not an option. Please restart game.")
            quit()

   print(f"Well done {name}, you earned {points} points!")

```
- Match-case selection is used to select correct mode based on user's input.
- Each case calls corresponding mode's subroutine, with a default points value of 0. 
    - Therefore, accumulated points do not carry over to other rounds or modes.
- If user does not enter a valid option, game quits.
- After subroutine is finished, a summary message is displayed using an f-string to get user's name and accumulated points.

## Programming Techniques

- Modules/Procedural Programming
- Selection (match-case selection and IF statement)
- Iteration (while loop)
- Lists
- Validation

user=input("Enter your move from-Rock,paper,scissor:- ").capitalize()
import random

l=['Rock','Paper','Scissor']
c=random.choice(l)
print("computer choose:- ",c)
if c=='Rock':
    if user=='Paper':
         print("Result:- ")
         print("You win")
    elif user=='Scissor':
         print("You lose")
    else:
         print("It's a Tie")
elif c=='Paper':
    if user=='Scissor':
         print("Result:- ")
         print("You win")
    elif c=='Rock':
         print("You lose")
    else:
         print("It's a Tie")
elif c=='Scissor':
    if user=='Rock':
         print("Result:- ")
         print("You win")
    elif c=='Paper':
         print("You lose")
    else:
         print("It's a Tie")
else:
     print("choose from rock,paper,scissors only")
     
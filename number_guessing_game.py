import random
def user_guess():
 a=int(input("enter the end point of the range"))
 r = random.randint(1,a)
 guess=0
 while(r!=guess):
    guess=int(input("enter your guess"))
    if guess>r :
        print("oops! too large, try again.")
    elif guess<r :
        print("oops! too small, try again.")
 print("Yayy! you guessed it correctly, the number is",guess)

def comp_guess():
 a=int(input("enter the end point of the range"))
 l=1
 h=a
 guess = 0

 while(l!=h):
           guess = random.randint(l,h)
           print("my guess is ",guess)
           b=input("if the guess is low enter 'L', if the guess is high enter 'H',\n if the guess is correct enter 'C', ")
           if(b=='L'):
               l= guess+1
           elif (b=='H'):
                h=guess-1
           elif (b== 'C'):
               l= guess
           else:
               print("wrong input")
 print("so the number is ",l)

x=0
while(x!=3):
 x=int(input("If you want to guess the number enter '1',\n If you want the computer to guess the number enter '2'\n if you want to stop the game enter '3'\n"))
 if(x==1):
    user_guess()
 elif(x==2):
    comp_guess()
print("Thanks for playing!")
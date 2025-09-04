import random

secret_num = random.randint(1,100)
attempt = 0
max_chances = 7
score = 100

print("🎲 Welcome to the Number Guessing Game!")
print("Guess the number between 1 and 100")
print("Remember you have only  7 chances ")
print("\n")


while attempt < max_chances:
   
   guess = int(input("Enter the number to guess🤔🤔:"))
   attempt += 1

   if guess > secret_num:
    print(" Too High!🤞 Try again.")
    score -=10

   elif guess < secret_num:
    print(" Too Low!!🤦‍♂️ Try again.")
    score-=10

   else: 
    print(" 🎉 correct! you guessed the number in ",attempt, "attempts")
    print("your final score is :",score)

    break    
else:
  print("sorr!, ypu've used all your chances!")
  print("the secret number was: ", secret_num)
  print("Betetr luck next time!")
  
    


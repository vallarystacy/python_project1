secret_number = 5
print("Welcome to Number Guessing Game!")
guess =int (input("Guess a number between 1 and 10:"))
attempts = 1
if guess == secret_number:
    print("Congratulations! you guessed correctly!")
    
elif guess> secret_number:
    print("too high")
else:
    print("too low")
while guess != secret_number:
    if guess > secret_number:
        print ("too high")
    else:
        print("too low")

    
    guess = int(input("guess again:"))
    attempts +=1

    
print("Congratulations! you guessed correctly!")
print("it took you", attempts,"attempts")

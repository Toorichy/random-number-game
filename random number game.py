generate a random number between 1 and 10 
secret_number = random.radiant(1, 10)
ask the user to guess 
guess = int(input("guess a number between 1 and 10:"))
check the guess
if guess == secret_number: 
    print("Correct! You guessed it!")
else:
    print("X wrong! The number was", secret_number) 
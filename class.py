import random 
def guessing_game():
    num_to_guess=random.randint(1,10)
    attempt=0
    print('wewlcome to guessing game!')
    print('guess a number from 1 to 10')
    while True:
        try:
            guess=int(input('enter a number: '))
            attempt+=1 
            if guess<num_to_guess:
                print('the num guess is too low')
            elif guess>num_to_guess:
                print('the num guess is too high')
            else:
                print(f'congratulation you nhave guess from the {attempt} attempt')
                break
        except ValueError: 
            print('please enter a valid num.')
guessing_game()                      

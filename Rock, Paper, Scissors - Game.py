import random

choices = ['paper' , 'rock' , 'scissors']

while True:
       player = input('Enter rock, paper , or scissors: ').lower()
       if player not in choices:
              print('Invalid choice, try  again.')
              continue
       Computer = random.choice(choices)
       print(f'Computer chose: {Computer}')
       
       if player == Computer:
              print ('Its a tie!')
       elif player == 'rock' and Computer == 'scissors':
              print('You win!')
       elif player == 'paper' and Computer == 'rock':
              print('You win!')
       elif player == 'scissors' and Computer == 'paper':
              print('You win!')
       else:
              print('You lose!')
       
       again = input('Play again? (Yes/No):').lower()
       if again != 'yes':
              print('Goodbye!')
              break
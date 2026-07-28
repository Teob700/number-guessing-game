import random

def generator(chances):
    number = random.randint(1, 100)
    for i in range(chances):
        guess = int(input(f'Attempt {i + 1}. Guess: '))
        if guess == number:
            print('Congratulations! You guessed the number!')
            return
    print(f'Sorry, you failed to guess the number. It was {number}.')

print('Hi!')
print('Generating a random number between 1 and 100. You have 5 chances to guess it!')

print('Available gamemodes:')
print('1. Easy: 10 chances')
print('2. Medium: 5 chances')
print('3. Hard: 3 chances')

choice = int(input('Enter your choice (1-3): '))

match choice:
    case 1:
        generator(10)
    case 2:
        generator(5)   
    case 3:
        generator(3)

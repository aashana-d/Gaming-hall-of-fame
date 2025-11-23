filename = input('Enter a filename: ')
print(f'<<WELCOME TO THE GAMING HALL OF FAME>>')
part_one = []
part_two = []

if filename == 'figures1.txt':
    with open('figures1.txt', 'r') as file:
        for line in file:
            alist = line.strip().split(',')
            part_one.append(alist[0])
            part_two.append(alist[1])
        for index in range(len(part_one)):
            print(f'{index + 1}.{part_one[index]}')

else:
    with open('figures2.txt', 'r') as file:
        for line in file:
            blist = line.strip().split(',')
            part_one.append(blist[0])
            part_two.append(blist[1])
        for index in range(len(part_one)):
            print(f'{index + 1}.{part_one[index]}')

play_again = 'y'
while play_again.lower() == 'y':
    number = int(input(f'\nPlease enter a number between 1 and {len(part_one)}: '))
    num_index = number - 1
    print(f'The chosen figure is {part_one[num_index]}')

    right_franchise = part_two[num_index]

    attempt = 0
    correctly_guessed = False

    while attempt < 3:
        print(f'ATTEMPT {attempt + 1}')
        guess1 = input('Guess the franchise: ')
        attempt = attempt + 1
        if guess1.lower() == right_franchise.lower():
            print('Correct! Well done, Player')
            correctly_guessed = True
            break
        else:
            print('Incorrect guess')

    if not correctly_guessed:
        print(f'Out of guesses! The correct answer was {right_franchise}')

    play_again = input('Play again (y/n)? : ')

print('Thanks for playing!')

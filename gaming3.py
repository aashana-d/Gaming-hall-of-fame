"""
You've spent years collecting power-ups, mastering combos, and learning every hero's backstory. Now is the perfect time to showcase your knowledge of key figures in gaming history. You'll be tested on your ability to match legendary video game characters to their respective franchises. Whether it's a pixelated plumber or a futuristic soldier, each guess brings you one step closer to proving your spot in the gaming hall of fame.

The accepted figures are attached given in the folder

The user selects a file of game figures, chooses a number, and tries to guess
the correct franchise with up to three hints.
"""

filename = input('Enter a filename: ')
print(f'<<WELCOME TO THE GAMING HALL OF FAME>>')

part_one = []      # stores figure name
part_two = []      # stores franchise

# File selection and reading
if filename == 'figures1.txt':
    with open('figures1.txt', 'r') as file:
        for line in file:
            alist = line.strip().split(',')     # strip removes extra spaces/newlines, split separates elements by comma
            part_one.append(alist[0])           # appending the figure name and franchise separately
            part_two.append(alist[1])

else:
    with open('figures2.txt', 'r') as file:
        for line in file:
            blist = line.strip().split(',')
            part_one.append(blist[0])
            part_two.append(blist[1])

# Display the list numbered from 1
for index in range(len(part_one)):       
    print(f'{index + 1}.{part_one[index]}')

total_pts_earned = 0
play_again = 'y'                # enables multiple rounds

while play_again.lower() == 'y':     

    number = int(input(f'\nPlease enter a number between 1 and {len(part_one)}: '))
    num_index = number - 1          # index starts at 0 but list shown starts at 1
    print(f'The chosen figure is {part_one[num_index]}')

    right_franchise = part_two[num_index]     # the franchise corresponding to the chosen figure

    attempt = 0
    correctly_guessed = False
    pt_earned = 0

    while attempt < 3:     
        
        print(f'ATTEMPT {attempt + 1}')
        star_hint = []         # for second hint

        if attempt == 1: 
            len_word = len(right_franchise.split())      # length of franchise in words
            print(f'Hint: The franchise has {len_word} word(s).')

        elif attempt == 2:
            for word in right_franchise.split():         # second hint with masked letters
                star_hint.append(word[0] + (len(word) - 1) * '*')
            print(f'Hint: The franchise is {" ".join(star_hint)}')           

        guess1 = input('Guess the franchise: ')
        attempt = attempt + 1         

        if guess1.lower() == right_franchise.lower():     
            print('Correct! Well done, Player')

            if attempt == 1:
                pt_earned = 3
            elif attempt == 2:
                pt_earned = 2
            elif attempt == 3:
                pt_earned = 1

            print(f'Points earned: {pt_earned}')
            total_pts_earned = total_pts_earned + pt_earned     
            break

    # If all attempts failed
    if pt_earned == 0:
        print(f'Out of guesses! The correct answer was {right_franchise}')
        print(f'Points earned: {pt_earned}')

    play_again = input('\nDo you want to play again? (y/n): ')

# Final score
print(f'\nTotal points: {total_pts_earned}')

if 0 <= total_pts_earned <= 5:
    print('Press F for better luck.')
elif 6 <= total_pts_earned <= 10:
    print('Checkpoint! Time to save.')
elif 11 <= total_pts_earned <= 15:
    print('Close call, almost a win.')
else:   
    print('Golden keyboard! Pro level!')

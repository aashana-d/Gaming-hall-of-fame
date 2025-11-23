'''
In this program we'll first ask the user to select a filename, then we'll display it and ask them for a number so that can access the file and get their chosen figure displayed in the relevant data. 
'''

filename = input('Enter a filename: ')    #user enters filename 
print(f'<<WELCOME TO THE GAMING HALL OF FAME>>')  
part_one = []     #two separate empty lists to later store figure names and franchise separately
part_two = []     

if filename == 'figures1.txt':        #if filename is 'figures1.txt' it proceeds and doesnt consider else, if not then it considers only else
    with open('figures1.txt','r') as file:      #with helps open the file correctly 
        for line in file:
            alist = line.strip().split (',')    #strip gets rid of extra unecessary newlines and spaces
                                                #split literally splits the line of code for into individual elements 
            part_one.append(alist[0])           #here we are appending (append is to add) the figures to a separte list and the franchise to a separate one.
            part_two.append(alist[1])
        for index in range (len(part_one)):     #range generates a sequence of numbers and len identifies the length of the required
            print(f'{index + 1}.{part_one[index]} - {part_two[index]}')  #we did index+1 as index starts from 0 but we want it to start from 1.
      
else:
    with open ('figures2.txt','r') as file:
        for line in file:
            blist = line.strip (). split (',')                              
            part_one.append(blist[0])
            part_two.append(blist[1])        
        for index in range (len(part_one)):
            print(f'{index + 1}.{part_one[index]} - {part_two[index]}')
            
number = input(f'\nPlease enter a number between 1 and {len(part_one)}: ')
number = int(number)       #we are converting the input from string to integer by int 
num_index = number - 1     #number-1 is done because the index starts from 0 but our number starts from 1
print (f'The chosen figure is {part_one[num_index]}')
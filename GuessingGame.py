print('Welcome to number guessing game :)')

secret_number=6
guess_count=0
while guess_count<3:
    guess= int (input('Guess the number: '))
    guess_count=guess_count+1
    
    if guess==secret_number:
      print('You win!!!Hurrraah!!')    
      break
else:
  print('You failed!:((')    #this else is part of while not if...in that case if we will get you failed each time we make wrong guess 
                              #but now we get to know at the 3rd last time
                      





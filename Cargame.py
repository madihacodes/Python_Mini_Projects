
print('******--Welcome to Car game--******')
print('***-Type help to access menu-***')
 

user_word=""
started=False
while user_word!='quit':
    user_word=input('>').lower()
    if user_word=='start':
       if started:
           print('The car has already started')
       else:
          started=True
          print('Car started-lets go')   #DRY -dont repeat yourself so insttaed of writing lower again and again we add it user_word=input('').lower()
   
    elif user_word=='stop':
       if not started:
          print('Car already stopped!') 
       else:
           started=False
           print('car stopped')
 
    elif user_word=='help':
      print('Type start-to start car')
      print('Type stop-to stop car')
      print('Type exit-to get out')
    elif user_word=='exit':
       break
    else:
     print('I dont understand that')




      
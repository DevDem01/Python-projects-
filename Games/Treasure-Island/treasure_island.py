print('''Aladdin looking at the lamp


            .-.
           [.-''-.,
           |  //`~\)
           (<| 0\0|>_
           ";\  _"/ \\_ _,
          __\|'._/_  \ '='-,
         /\ \    || )_///_\>>
        (  '._ T |\ | _/),-'
         '.   '._.-' /'/ |
         | '._   _.'`-.._/
   snd   ,\ / '-' |/
         [_/\-----j
    _.--.__[_.--'_\__
   /         `--'    '---._
  /  '---.  -'. .'  _.--   '.
  \_      '--.___ _;.-o     /
    '.__ ___/______.__8----'
''')
print("Welcome to Treasure Island")
print ("Your mission is to find the treasure.")
choice1=input("Left or Right? ").lower().strip()
if(choice1=="right"):
    print("Fall into a hole. Game Over")
elif(choice1=="left"):
     choice2=input("Swim or Wait ").lower().strip()
     if(choice2=="wait"):
          print("Which door?")
          choice3=input("Blue, Red,or Yellow ").lower().strip()
          if(choice3=="yellow"):
               print("You Win")
          elif(choice3=="blue"):
               print("Eaten by beasts. Game Over")
          elif(choice3=="red"):
               print("Burned by fire. Game Over")
else:
     print("Game Over")
          
          



   
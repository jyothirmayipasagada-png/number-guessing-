import random
guess=random.randint(1,100)
while True:
  try: 
    user=int(input("make eh number"))
    if user<guess:
        print("Too low")
    elif user>guess:
      print("Too high")
    else:
      print("Congratulations")
      break
  except ValueError:
      print("value error")

 

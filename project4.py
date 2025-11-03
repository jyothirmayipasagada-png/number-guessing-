print("welcome to quiz!")
playing=input("do you want to play? ")
if playing.lower()!="yes":
 quit()
print("lets play")
score=0
answer=input("what does cpu stand for?")
if answer.lower()==("central processing unit"):
               print("correct")
               score+=1
else:
               print("inncorrect")
        
answer=input("what does j stand for")
if answer.lower()=="jyo": 
               print("correct")
               score+=1
else:
               print("inncorrect")
              
print("you got"+str(score)+"questions correct!")

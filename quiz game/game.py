import os

questions = [   
   {"Q1" : "What is the captial of India", "ANS1" : "DELHI"},
   {"Q2" : "What is 1111 + 9999",  "ANS2" : "11110"},
   {"Q3" : "what is full form of os",  "ANS3" : "operating system"}
   ]

if os.path.exists("highscore.txt"):
    with open("highscore.txt") as f:
      highscore = int(f  .read())
      print(f"Your Highscore Is : {highscore}" )
else:
    print("No Previous Highscore Recorded")


score = 0
def start():
   strt = input("Do you want to play the quiz game (y/n)")
   global score 

   if strt == "y" or strt == "Y":
      print("lets start the game!!")

      print(questions[0]["Q1"])
      ans1 = input("ans ?")
      if ans1 == "delhi" or ans1 == "Delhi":
          score = score + 10
          print("CORRECT ANSWER ")
          print(score)
      else:
         print("zero points!")  

      print(questions[1]["Q2"])
      ans2 = input("ans ?")

      if ans2 == "11110":
          score = score + 10
          print("CORRECT ANSWER ")
          print(score)
      else:
         print(score)  
      
      print(questions[2]["Q3"])
      ans3 = input("ans ?")

      if ans3 == "operating system":
          score = score + 10
          print("CORRECT ANSWER ")
          print(score)
      else:
         print(score)  
   
   
   else:
      print("Thanks for visiting")
    
start()


with open("highscore.txt","w") as f:
   f.write(str(score))



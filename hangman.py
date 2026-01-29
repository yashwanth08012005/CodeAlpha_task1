import random
def hangman():
          w=["manager","teamlead","tester","debugger","deployer","teamlead"]
          word=random.choice(w)
          attempt=6
          guess=["_"]*len(word)
          guesslet=[]
          print("welcome to HANGMAN")
          print("Guess Thes Word:",guess)
          while(attempt>0 and "_" in guess):
                    guessed=input("enter the letter  :").lower()
                    if guessed in guesslet:
                              print("good job")
                              continue
                    guesslet.append(guessed)
                    if guessed in word:
                              print("Good prediction you are on the way to get the answer")
                              for i in range(len(word)):
                                        if word[i]==guessed:
                                                  guess[i]=guessed
                    else:
                              attempt-=1
                              print("Wrong guess you have",attempt,"attempts left")
          if "_" not in guesslet:
                    print("sucess")
          else:
                    print("you lost the game")
hangman()

                              
                    
                    

import random

secret_number = random.randint(1, 5)
guess = int(input("Guess a number between 1 and 10: "))

while guess != secret_number:
   guess = int(input("Try to  guess a number between 1 and 10: "))


print("Congratulations! You guessed the number!")
  
  

#print(f"the evnt is in {my_event["city"]} and has {my_event["tickets_left"]} tickets left")
#my_event["tickets_left"] = 4
#my_event["date"] = "2024-07-01"
# Goal: Only print the scores that are 70 or higher 
#scores = [45, 88, 92, 30, 75, 95]
#for x in scores: 
  #  if x > 70: 
  #      print(f"x is {x}")
  #  else:
  #      print("score is less than 70")




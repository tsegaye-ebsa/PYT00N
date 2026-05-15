import random

task=[]
leave= True


while leave:
  select=input("Welcome to your task manager! press 1 to add a task, press 2 to view your tasks, press 3 to exit ")
  if select == "1":
   task.append(input("What is your task? "))
  elif select == "2":
      print("Here are your tasks: ")
      inde = 1
      if len(task) == 0:
           print("You have no tasks!") 
      else:
          for x in task:
            inde += 1
            print(f"task{inde}: {x}")
  elif select == "3":
   ask=int(input("enter task numebr you want to remove "))
   if 0 > len(task) < ask:
    print("task not found")
   else:
    task.pop(ask-1)
  else:
    leave= False
  

    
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




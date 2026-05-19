import requests

amount= int(input("How much money do you want to convert? "))
dollar = input("(e.g. USD, EUR, GBP) ").upper()
the_currency = input("What currency do you want to convert to? (e.g. EUR, GBP, JPY) ")
data_to_send = requests.get(f"https://api.exchangerate-api.com/v4/latest/{dollar}")
data= data_to_send.json()
change = data["rates"][the_currency] 
print (f" 1 one {dollar} is equal to {data['rates'][the_currency]} {the_currency}")
mooney= (amount * change)
print(f"{amount} usd is equal to {mooney} {the_currency}")
print(data["rates"][the_currency])

    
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




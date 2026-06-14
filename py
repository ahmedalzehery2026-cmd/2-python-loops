corcet = "python"
answer = " "
f = 0
s = 3
lose = False
while corcet != answer and not lose:
    if f < s:
      answer = input("What is the best language for AI ?")
      f += 1
    else:
      lose = True
      
if lose:
  print("you lose 😞")
else:
  print("you win 😁")

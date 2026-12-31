stud = int (input ("How many students on the course?"))
grps = int (input ("Desired group size?"))    
if (stud%grps==0):
  # didnt know that : character has to be written after if or else or elif conditional statements
  print (f"grps no.: {stud//grps}")
  # / here is going to do float division and if its 8/2 then answer is 4.0, for 8//2 its 4 (integer division)
else:
  print (f"grps no.: {stud//grps+1}")
#trying to see if prompting and printing are the same things
name = input ("Enter thy name:")
print ("Enter thy name:")
name = input ()
print ("Thy name is : " + name)
#they're not the same
year = input ("Enter thy birth year : ")
year = int(year)
#Understood that all input is infact in str and needs to be converted to int 
#year = int(input("Enter thy birth year : ")) wd do the same in one line
print ("Your age is :", (2026-year))
#checking whether I can print a number as the answer to the string right after by '+' operator
#learning : it will be considered as concatenation and a string and int cant be concatenated
num = 10*25
name = "Rishit"
print ("The number is : " + str(num))
#the extra space in the next line while printing is a separator and thus to make it look same we added a space inside quotes cause concatenation adds both strings exactly as they are
print ("The number is :",num)
#Checking if we can print something more after a variable in comma separated format ('+' concatenation works anyways)
print ("The number is :",num, "Hello")
#f strings
print (f"Hello this is {name} of age {num}")
#end argument
#number of spaces inside end actually denotes no. of spaces which will be put in before the next line
print ("Hello ", end = "")
print ("there", end = " ")
print ("martian")
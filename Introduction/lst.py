#numpy is devloped by Travis Oliphant in 2005


temperature=[32.5,31.8,33.0,35.2,36.6]

total=0
for temp in temperature:
    total+=temp
    
average=total/len(temperature)
print(average)


#it is very big problem to stores large value of data in list and perfrom it makes our program very slow and bad way of programming 
#so for storing large value of data we use numpy so we pass the list in numpy it markes the array of it
#we can perform mathematical operations without using loops

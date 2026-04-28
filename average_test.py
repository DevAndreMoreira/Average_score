from time import sleep
def average(x , y):
    print ("Calculating" , end="" , flush=True)
    sleep (0.5)
    for c in range (0,3):
        sleep (0.5)
        print ("." , end="" , flush=True)
    average = (x + y) / 2
    print ("\n--------")
    print (" Results")
    print ("--------")
    if average >= 70:
        print (f"Average = {average}\nStatus: Aproved")
    elif average >= 50:
        print (f"Average = {average}\nStatus: Final exam")
    else:
        print (f"Average = {average}\nStatus: Failed")


print ("-" * 16)
print ("Final Exam Grade")
print ("-" * 16)
e1 = float(input("What's your 1˚ test score: "))
e2 = float(input("What's your 2˚ test score: "))
average(e1 , e2)





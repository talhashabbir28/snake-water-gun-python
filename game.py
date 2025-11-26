import random
computer=random.choice([1,-1,0])
youstr=input("Enter your choice, ")
your_dict={"s":1,"w":-1,"g":0}
reverse_dict={1:"Snake",-1:"Water",0:"Gun"}

you=your_dict[youstr]

print(f"You entered {reverse_dict[you]}\nComputer entered {reverse_dict[computer]}")

if(computer==you):
    print("Draw")
else:
    if(computer==-1 and you==1):
        print("You win!")
    elif(computer==-1 and you==0):
        print("You lose!")
    elif(computer==1 and you==-1):
        print("You lose!")
    elif(computer==1 and you==0):
        print("You win!")
    elif(computer==0 and you==-1):
        print("You win!")
    elif(computer==0 and you==1):
        print("You lose")
          
    else:
        print("Somthing went Wrong")  


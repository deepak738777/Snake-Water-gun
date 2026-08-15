import random
def game():
    comp=random.choice([1,2,3])
    player=input("Enter your choice ,snake (s),water(w),gun(g): ")
    l={"s" or "S":1,"w" or "W":2,"g" or "G":3}
    revl={1:"snake",2:"water",3:"gun"}
    you=l[player]


    print(f"Your choice is {revl[you]}\ncomputer choice is {revl[comp]}")
    if (you==comp):
        print("draw")
    else:
        if(you==1 and comp==2):
            print("snake wins,you win ")
        elif(you==1 and comp==3):
            print("gun wins,you loose")
        elif(you==2 and comp==1):
            print("snake wins,you loose")
        elif(you==2 and comp==3):
            print("water wins ,you win")
        elif(you==3 and comp==1):
            print("gun wins ,you win")
        elif(you==3 and comp==2):
            print("water wins ,you loose")
        else:
            print("enter a valid choice ")
while True:
    game()
    again=input("wanna try again? (y/n): ")
    if again.lower()=="y":
        continue
    elif again.lower()=="n":
        break
    else:
        print("Are u dumb?<(x x)>.....No offentce but,i dont play wth dumb people")
        break

    



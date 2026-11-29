def love_calculator(name1,name2):
    tru=0
    luv=0
    for i in name1:
        if i in "true":
            tru+=1
    for i in name1 :
        if i in "love":
            luv +=1
    for i in name2:
        if i in "true":
            tru+=1
    for i in name2 :
        if i in "love":
            luv +=1
    print(tru, luv, sep="", end="%")


name1 = input("Enter your name: ").lower()
name2 = input("Enter your partner's name: ").lower()
love_calculator(name1, name2)
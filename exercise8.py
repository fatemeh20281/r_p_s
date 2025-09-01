

while True:
    user1 = input("user1 choose [rock,paper or scissor]:").lower()
    user2 = input("user2 choose [rock,paper or scissor]:").lower()
    if user1==user2:
        print("tie")
    elif (user1=="rock"and user2=="scissor")or \
         (user1=="scissor"and user2=="paper")or \
         (user1=="paper"and user2=="rock"):
             print("user 1 is winer")
    elif (user1=="scissor"and user2=="rock")or \
         (user1=="paper"and user2=="scissor")or \
         (user1=="rock"and user2=="paper"):
        print("user 2 is winer")
    else:
        print("e_enter")




























def player_choice(player,cards,discard):
    choice = False
    while choice not in ["1","2","3"]:
        choice = input("to end game press 1 to get new card press 2 to get top discard press 3: ")
    if choice == "1":
        return "end"
    elif choice == "2":
        card = cards.pop()
        print(card)
        choice = False
        while choice not in ["1","2"]:
            choice = input("to use the card press 1 to dumpt press 2: ")
        if choice == "1":
            make_change(player,card)
        elif choice == "2":
            discard.append(card)
    elif choice == "3":
        card = discard.pop()
        make_change(player,card)



def comp_logic(comp,familier_c,cards,discard):
    known_c = [comp[1][i]for i in range (len(comp[0])) if i in familier_c]
    if len(known_c) == 4:
        if sum(known_c) <= 5:
            return "end"
    else:
        if discard[-1][0] <= 1:
            card = discard.pop(-1)
            comp_insert(comp,card,familier_c,discard)
        else:
            card = cards.pop()
            if len(familier_c) < 4:
                comp_insert(comp,card,familier_c,discard)
            else:
                s = 0
                for k in familier_c:
                    if k < card[0]:
                        s += 1
                if s == 4:
                    discard.append(card)
                else:
                    comp_insert(comp,card,familier_c,discard)

def comp_insert(comp,card,familier_c,discard):
    if familier_c == 4:
        s = 0
        for c in comp:
            if comp[0]<card[0]:
                s+= 1
        if s == 4:
            discard.append(card)
            return
    for k in familier_c:
        if comp[k][0]> card[0]:
            discard.append(comp[k])
            comp[k] = card
            return
    for i in range (len(comp)):
        if i not in familier_c:
            discard.append(comp[i])
            comp[i] = card
            familier_c.append(i)

def make_change(player, card, discard):
    choice = False
    while choice not in ["0","1","2","3"]:
        choice = input("enter the indexs of the cars you wont to change: ")
    discard.append(player[1][int(choice)])
    player[1][int(choice)] = card
    print("card change sexesfully")

 
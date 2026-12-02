from random import shuffle
def creat_cards():
    cards = []
    imeg = ["♦","♣","♥","♠"]
    for i in imeg:
        for r in range(2,14):
            cards.append([r,i])
    return cards


def addet_cards(cards:list):
    for c in cards:
        if c[0] == 12:
            c.append("Q")
        elif c[0] == 13:
            c.append("K")
        elif c[0] == 14:
            c.append("A")
            c[0] = 1
        elif c[0] == 11:
            c.append("J")
            c[0] = 0
        elif c[0] == 7:
            c.append(7)
            c[0] = 0
        else:
            c.append(c[0])
    shuffle(cards)
    return cards



def diler(player:list,cards:list):
    for i in range(4):
        player.append(cards.pop())


def print_cards(player) -> list:
    to_print = []
    for i in range(0,4):
        if i > 2 or i < 3:
            to_print.append(f"[{i}]{player[i][1]}{player[i][2]} ")
        else:
            to_print.append(f"[{i}]?")
    return to_print


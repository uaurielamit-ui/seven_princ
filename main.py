import data
import logic

def main():
    cards = data.addet_cards(data.creat_cards())
    discard = []
    comp = ["computer",[]]
    player = [input("enter your name: "),[]]
    data.diler(player[1],cards)
    data.diler(comp[1],cards)
    comp_fam = [0,3]
    discard.append(cards.pop())
    p_move,c_move = False,False
    to_stop = False
    while not to_stop:
        print(f"{player[0]}  your card are {" | ".join(data.print_cards(player[1]))}")
        print(f"top discard: {discard[-1][1],discard[-1][2]}")
        p_move = logic.player_choice(player,cards,discard)
        c_move = logic.comp_logic(comp[1],comp_fam,cards,discard)
        if p_move != "end" or c_move != "end" or cards != []:
            to_stop = True
    winner = None
    s_comp = 0
    s_player = 0
    for c in comp[1]:
        s_comp += c[0]
    for p in player[1]:
        s_player += p[0]
    if s_comp>s_player:
        winner = player[0]
    elif s_comp<s_player:
        winner = comp[0]
    print(f"""
    ========================
    final resolt:
    {player[0]}  your card are {" | ".join(data.print_cards(player[1]))}: {s_player}
    compyuter:  {" | ".join(data.print_cards(player[1]))}: {s_comp}
    {winner} winn!!!
    """)

main()
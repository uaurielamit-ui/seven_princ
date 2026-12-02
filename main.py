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
    discard.append(cards.pop)
    p_move,c_move = False,False
    while p_move != "end" or c_move != "end" or cards != []:
        print(f"your card are {" | ".join(data.print_cards(player[1]))}")
        print(f"top discard: {discard[-1]}")
        p_move = logic.player_choice(player,cards,discard)
        c_move = logic.comp_logic(comp[1],comp_fam,cards,discard)
    winner = None
    s_comp = [comp[1][i]for i in range (len(comp[0]))]
    s_player = [player[1][i]for i in range (len(player[0]))]
    if sum(s_comp)>sum(p_comp):
        winner = player[0]
    elif sum(s_comp)<sum(p_comp):
        winner = comp[0]
    print(f"""
    ========================
    final resolt:
    {player[0]}:  {data.print_cards(player)} = {sum(s_player)}
    compyuter:    {data.print_cards(comp)} = {sum(s_comp)}
    {winner} winn!!!
    """)

main()
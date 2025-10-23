from utils.deck import create_deck, shuffle, compare_cards


def create_player(name="AI"):
    player = {"name": name, "hand": [], "won_pile": []}
    return player

    
def init_game():
    player1 = create_player("ori")
    player2 = create_player()
    deck = create_deck()
    shuffle(deck)
    for card in shuffle(deck):
        if len(player1["hand"]) == 26:
            player2["hand"].append(card)
        else:
            player1["hand"].append(card)
    game = {"player 1": player1, "player 2": player2 , "deck": shuffle(deck)}
    return game




def play_round(player1:dict, player2:dict):
   
        p1_card = player1["player 1"]["hand"].pop()
        p2_card = player2["player 2"]["hand"].pop()
        round = compare_cards(p1_card, p2_card)
        if round == "p1":
            player1["player 1"]["won_pile"].append(p2_card)
            player1["player 1"]["won_pile"].append(p1_card)
        if round == "p2":
            player2["player 2"]["won_pile"].append(p1_card)
            player2["player 2"]["won_pile"].append(p2_card)
        
        print(f"the winner is {round} ")
    
        


import random


def check_value(value: str):
    new_value = 0
    match value:
        case "2":
            return int(value)
        case "3":
            return int(value)
        case "4":
            return int(value)
        case "5":
            return int(value)
        case "6":
            return int(value)
        case "7":
            return int(value)
        case "8":
            return int(value)
        case "9":
            return int(value)
        case "10":
            return int(value)
        case "J":
            new_value = 11
        case "Q":
            new_value = 12
        case "K":
            new_value = 13
        case "A":
            new_value = 14
    return new_value


def create_card(rank: str, suite: str):
    card_template_dic = {"rank": rank, "suite": suite, "value": check_value(rank)}
    cards_deck = {}
    cards_deck.update(card_template_dic)
    return cards_deck


def compare_cards(p1_card: dict, p2_card: dict):
    if p1_card["value"] > p2_card["value"]:
        return "p1"
    if p2_card["value"] > p1_card["value"]:
        return "p2"
    else:
        return "WAR"


def create_deck():
    deck = []
    card = {}
    suite = ["H", "C", "S", "D"]
    for s in suite:
        for rank in range(1, 14):
            if 2 <= rank <= 10:
                card = create_card(str(rank), s)
            match rank:
                case 1:
                    card = create_card("A", s)
                case 11:
                    card = create_card("J", s)
                case 12:
                    card = create_card("Q", s)
                case 13:
                    card = create_card("K", s)
            if card is not None:
                deck.append(card)
    return deck


def shuffle(deck: list[dict]):
    for _ in range(1000):
        index1 = random.randrange(52)
        index2 = random.randrange(52)
        if index1 != index2:
            deck[index1], deck[index2] = deck[index2], deck[index1]
    return deck



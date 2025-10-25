alphabet = "abcdefghijklmnopqrstuvwxyzæøå"

def bogstav_til_tal(bogstav):
    return alphabet.index(bogstav) + 1 #ændrer indekset så fx c = 3

def tal_til_bogstav(tal):
    # 0 indeksering så vi skal trække en fra (a=0 osv)
    return alphabet[tal - 1]


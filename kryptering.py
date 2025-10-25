alphabet = "abcdefghijklmnopqrstuvwxyzæøå"

def bogstav_til_tal(bogstav):
    return alphabet.index(bogstav) + 1 #ændrer indekset så fx c = 3

def tal_til_bogstav(tal):
    # 0 indeksering så vi skal trække en fra (a=0 osv)
    return alphabet[tal - 1]

def krypter(klartekst, nøgle):
    if len(klartekst) > len(nøgle):
        raise ValueError("klartekst længde er længere end nøglen")
    
    kryptering = "" # laver en tom streng vi kan bruge senere
    # loop gennem hvert bogstav og find Vigenère kryptering
    for i in range(0,len(klartekst)):
        bogstav = klartekst[i]
        bogstav_nøgle = nøgle[i]

        krypteret_tal = bogstav_til_tal(bogstav) + bogstav_til_tal(bogstav_nøgle)
        if krypteret_tal > 29: # over 29 -> træk 29 fra for at vende tilbage til start af alphabetet (a) 
            krypteret_tal -= 29

        krypteret_bogstav = tal_til_bogstav(krypteret_tal)

        kryptering += krypteret_bogstav

    return kryptering


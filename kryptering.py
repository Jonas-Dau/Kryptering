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

def dekrypter(kryptering, nøgle):
    if len(kryptering) > len(nøgle):
        raise ValueError("kryptering længde er længere end nøgle længde")

    dekryptering = ""
    for i in range(0,len(kryptering)):
        bogstav = kryptering[i]
        bogstav_nøgle = nøgle[i]

        dekrypteret_tal = bogstav_til_tal(bogstav) - bogstav_til_tal(bogstav_nøgle)
        if dekrypteret_tal <= 0: # samme regel, bare omvendt
            dekrypteret_tal += 29

        dekrypteret_bogstav = tal_til_bogstav(dekrypteret_tal)
        dekryptering += dekrypteret_bogstav

    return dekryptering

klartekst = "matematik"
nøgle = "programmering"

kryptering = krypter(klartekst, nøgle)
dekryptering = dekrypter(kryptering, nøgle)

print("Klartekst:", klartekst)
print("Nøgle:    ", nøgle)
print("Krypteret:", kryptering)
print("Dekrypteret:", dekryptering)

import streamlit as st

st.title("Vigenère kryptering og dekryptering")

valg = st.radio("Vælg funktion:", ["Krypter", "Dekrypter"])

klartekst = st.text_input("Indtast tekst:")
nøgle = st.text_input("Indtast nøgle:")

if st.button("Kør"):
    try:
        if valg == "Krypter":
            resultat = krypter(klartekst.lower(), nøgle.lower())
            st.success(f"Krypteret tekst: {resultat}") # f sætter resultatet ind i strengen 
        else:
            resultat = dekrypter(klartekst.lower(), nøgle.lower())
            st.success(f"Dekrypteret tekst: {resultat}")

    except Exception as e:
        st.error(f"Fejl: {e}")


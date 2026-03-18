def prosjecna_duzina_rijeci(txt):
    posebni_znakovi = ",.:;-?!-"
    for znak in posebni_znakovi:
        txt = txt.replace(znak, " ")
    txt = txt.replace("\n", " ")
    
    # Podijeli na riječi i filtriraj samo one s slovima
    # rijeci = [rijec for rijec in txt.split() if rijec.isalpha()]

    rijeci = []
    for rijec in txt.split():
        if rijec.isalpha():
            rijeci.append(rijec)

    
    if not rijeci:
        print("Nema riječi u tekstu.")
        return
    
    prosjek = sum(len(rijec) for rijec in rijeci) / len(rijeci)
    print(f"Prosječna dužina riječi: {prosjek}")

    ## Primjer korištenja funkcije prosjecna_duzina_rijec:
    ## prosjecna_duzina_rijeci("funcioner voli funkcije")
